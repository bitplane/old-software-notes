#!/usr/bin/env python3
"""Read PatternMaker 7.x PAT drawings and MTB measurement tables as JSON."""

import argparse
import json
import math
from pathlib import Path
import re
import sys


class PatError(ValueError):
    """The file is outside the supported PAT drawing subset."""


TOKEN = re.compile(
    r'(?P<space>\s+|//[^\r\n]*|/\*.*?\*/)'
    r'|(?P<string>"(?:[^"\\\r\n]|\\.)*")'
    r'|(?P<number>[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[Ee][+-]?\d+)?)'
    r'|(?P<name>[A-Za-z_][A-Za-z_0-9]*)'
    r'|(?P<punct>==|!=|[!(){}\[\],;=])'
    r'|(?P<invalid>.)',
    re.DOTALL,
)
VERSION = re.compile(r"(?im)^\s*// Created by Version ([^\r\n]+)")
DECLARATIONS = {"object", "point", "selection", "double", "string"}
SETTINGS = {
    "color", "pattern", "line", "grid", "origin", "scale", "printer_area",
    "printer_origin", "marker_area", "marker_origin", "marker_width",
    "marker_fabric", "marker_style", "marker_notes", "set_layer_cutratio",
}


class Parser:
    def __init__(self, source):
        self.tokens = []
        for match in TOKEN.finditer(source):
            if match.lastgroup != "space":
                self.tokens.append(match)
                if len(self.tokens) > 600_000:
                    raise PatError("PAT token limit exceeded")
        self.pos = 0

    def peek(self):
        return self.tokens[self.pos].group().lower() if self.pos < len(self.tokens) else ""

    def accept(self, value):
        if self.peek() == value:
            self.pos += 1
            return True
        return False

    def require(self, value):
        if not self.accept(value):
            raise self.error(f"expected {value!r}")

    def error(self, message):
        if self.pos == len(self.tokens):
            return PatError(f"{message} at end of file")
        token = self.tokens[self.pos]
        return PatError(f"{message} at character {token.start() + 1}: {token.group()!r}")

    def name(self):
        if self.pos == len(self.tokens) or self.tokens[self.pos].lastgroup != "name":
            raise self.error("expected identifier")
        name = self.peek()
        self.pos += 1
        return name

    def comma_list(self, end, item):
        values = []
        if not self.accept(end):
            values.append(item())
            while self.accept(","):
                values.append(item())
            self.require(end)
        return values

    def identifier(self, name):
        if self.accept("("):
            return ("call", name, self.comma_list(")", self.expression))
        index = None
        if self.accept("["):
            index = self.expression()
            self.require("]")
        return ("var", name, index)

    def atom(self):
        if self.accept("!"):
            return ("not", self.atom())
        if self.pos < len(self.tokens):
            match = self.tokens[self.pos]
            if match.lastgroup == "name":
                return self.identifier(self.name())
            if match.lastgroup == "string":
                self.pos += 1
                escapes = {'\\': '\\', '"': '"', 'n': '\n', 'r': '\r', 't': '\t'}
                value = re.sub(r'\\(.)', lambda m: escapes.get(m[1], m[0]), match[0][1:-1])
                return ("value", value)
            if match.lastgroup == "number":
                self.pos += 1
                raw = match[0]
                value = float(raw) if any(c in raw for c in ".eE") else int(raw)
                if not math.isfinite(float(value)):
                    raise PatError("non-finite number")
                return ("value", value)
        raise self.error("expected value")

    def expression(self):
        left = self.atom()
        if self.accept("=="):
            return ("eq", left, self.atom())
        if self.accept("!="):
            return ("ne", left, self.atom())
        return left

    def declaration(self):
        self.name()
        variables = self.comma_list(";", lambda: self.identifier(self.name()))
        return ("declare", variables)

    def block(self):
        self.require("{")
        statements = []
        while not self.accept("}"):
            statements.append(self.statement())
        return statements

    def branch(self):
        return self.block() if self.peek() == "{" else [self.statement()]

    def statement(self):
        if self.accept("if"):
            self.require("(")
            condition = self.expression()
            self.require(")")
            yes = self.branch()
            no = self.branch() if self.accept("else") else []
            return ("if", condition, yes, no)
        if self.peek() in DECLARATIONS:
            return self.declaration()
        target = self.identifier(self.name())
        if target[0] == "var":
            self.require("=")
            statement = ("assign", target, self.expression())
        else:
            statement = ("expression", target)
        self.require(";")
        return statement

    def parse(self):
        declarations = []
        functions = {}
        while self.peek():
            if self.peek() in DECLARATIONS:
                declarations.append(self.declaration())
            else:
                name = self.name()
                if name in functions:
                    raise self.error(f"duplicate function {name}")
                self.require("(")
                self.require(")")
                functions[name] = self.block()
        if "main" not in functions:
            raise PatError("PAT has no main()")
        return declarations, functions


def attributes(args, names):
    if len(args) > len(names):
        raise PatError("too many fields in object")
    return dict(zip(names, args))


class Drawing:
    def __init__(self, functions):
        self.functions = functions
        self.variables = {}
        self.locals = []
        self.calls = []
        self.objects = []
        self.last_object = None
        self.groups = []
        self.symbols = {}
        self.layers = {}
        self.settings = {}
        self.budget = 400_000
        self.commands = {
            "newobject": self.new_object, "addpoint": self.add_point,
            "name_object": self.name_item, "name_point": self.name_item,
            "addarrow": self.add_arrow, "arrow_break": self.arrow_break,
            "notch_type": self.notch_type,
            "newselection": self.new_selection, "select": self.select,
            "deselect": list.clear, "group": self.group, "name_group": self.name_group,
            "symbol": self.symbol, "erase": self.erase, "marker_piece": self.marker_piece,
            "set_layer": self.set_layer, "block_loaded": self.block_loaded,
            "is_function": self.is_function,
        }

    def new_object(self, kind, *args):
        kind = kind.upper()
        style = ("colour", "fill", "line_style", "layer")
        if kind == "POLY":
            fields = style + ("line_width",)
        elif kind in {"TEXT", "SYMBOL"}:
            fields = (("text" if kind == "TEXT" else "symbol"), "angle_radians",
                      "width", "height")
            fields += (("font",) if kind == "TEXT" else ()) + style
        elif kind == "DIM":
            fields = ("colour", "dimension_type", "line_style", "layer")
        else:
            raise PatError(f"unsupported object type {kind!r}")
        obj = {"id": len(self.objects), "type": kind, **attributes(args, fields), "points": []}
        self.objects.append(obj)
        self.last_object = obj
        return obj

    def add_point(self, x, y, kind):
        if self.last_object is None:
            raise PatError("point before first object")
        pnt = {"x": x, "y": y, "type": kind.upper()}
        self.last_object["points"].append(pnt)
        return pnt

    @staticmethod
    def name_item(item, name):
        item["name"] = name

    @staticmethod
    def notch_type(pnt, kind, direction):
        pnt["notch"] = {"type": kind.upper(), "direction": direction}

    @staticmethod
    def add_arrow(pnt, obj, dx, dy, name=""):
        if not any(member is pnt for member in obj["points"]):
            raise PatError("grading arrow attached to a point outside its object")
        pnt["grade"] = {"name": name, "dx": dx, "dy": dy, "breakpoints": {}}

    @staticmethod
    def arrow_break(pnt, layer, dx, dy):
        pnt["grade"]["breakpoints"][layer] = [dx, dy]

    @staticmethod
    def new_selection(kind):
        if kind.upper() != "OBJECT":
            raise PatError(f"unsupported selection type {kind}")
        return []

    @staticmethod
    def select(selection, obj):
        if not any(member is obj for member in selection):
            selection.append(obj)

    def group(self, selection):
        self.groups.append({"members": [obj["id"] for obj in selection]})

    def name_group(self, obj, name):
        for group in reversed(self.groups):
            if obj["id"] in group["members"]:
                group["name"] = name
                return
        raise PatError("named group has no members")

    def symbol(self, selection, name, x, y):
        self.symbols[name] = {"anchor": [x, y], "members": [obj["id"] for obj in selection]}

    @staticmethod
    def erase(selection):
        for obj in selection:
            obj["erased"] = True

    @staticmethod
    def marker_piece(obj, bundle):
        obj["marker_bundle"] = bundle
        return obj

    def set_layer(self, number, visible, name, colour):
        self.layers[number] = {"name": name, "visible": visible.upper() == "ON", "colour": colour}

    def block_loaded(self, name):
        return name in self.symbols

    @staticmethod
    def is_function(name):
        if name.lower() != "version":
            raise PatError(f"unsupported feature check for {name!r}")
        return 1

    def environment(self, name):
        for scope in reversed(self.locals):
            if name in scope:
                return scope
        if name in self.variables:
            return self.variables
        raise PatError(f"unknown variable {name!r}")

    @staticmethod
    def array_index(value, length):
        if not isinstance(value, int) or not 0 <= value < length:
            raise PatError(f"array index out of range: {value!r}")
        return value

    def variable(self, name, index):
        scope = self.environment(name)
        if index is None:
            return scope, name
        array = scope[name]
        return array, self.array_index(self.evaluate(index), len(array))

    def call(self, name, args):
        if name in self.commands:
            return self.commands[name](*args)
        if name in SETTINGS:
            if name in {"marker_notes", "set_layer_cutratio"}:
                entry, value = args
                self.settings.setdefault(name, {})[entry] = value
            else:
                self.settings[name] = args
            return None
        if name in self.functions and not args:
            if name in self.calls or len(self.calls) >= 48:
                raise PatError("recursive or deeply nested PAT call")
            self.calls.append(name)
            self.locals.append({})
            self.run(self.functions[name])
            self.locals.pop()
            self.calls.pop()
            return None
        raise PatError(f"unsupported call: {name}({len(args)} arguments)")

    def evaluate(self, expr):
        kind, *args = expr
        if kind == "value":
            return args[0]
        if kind == "var":
            holder, key = self.variable(*args)
            return holder[key]
        if kind == "call":
            name, params = args
            return self.call(name, [self.evaluate(param) for param in params])
        if kind == "not":
            return not self.evaluate(args[0])
        if kind == "eq":
            return self.evaluate(args[0]) == self.evaluate(args[1])
        if kind == "ne":
            return self.evaluate(args[0]) != self.evaluate(args[1])
        raise PatError(f"unsupported expression {kind!r}")

    def run(self, statements):
        for kind, *args in statements:
            self.budget -= 1
            if self.budget < 0:
                raise PatError("PAT drawing statement limit exceeded")
            if kind == "declare":
                scope = self.locals[-1] if self.locals else self.variables
                for target, name, index in args[0]:
                    if target != "var" or name in scope:
                        raise PatError(f"invalid declaration: {name!r}")
                    if index is None:
                        scope[name] = 0
                    else:
                        length = self.array_index(self.evaluate(index), 100_001)
                        self.budget -= length
                        if self.budget < 0:
                            raise PatError("PAT variable limit exceeded")
                        scope[name] = [0] * length
            elif kind == "assign":
                _, name, index = args[0]
                value = self.evaluate(args[1])
                holder, key = self.variable(name, index)
                holder[key] = value
            elif kind == "if":
                condition, yes, no = args
                self.run(yes if self.evaluate(condition) else no)
            else:
                self.evaluate(args[0])


def read_source(path):
    with Path(path).open("rb") as stream:
        raw = stream.read(8 * 1024 * 1024 + 1)
    if len(raw) > 8 * 1024 * 1024:
        raise PatError("file exceeds the reader's 8 MiB input limit")
    if raw.startswith(b"\xef\xbb\xbf"):
        return raw.decode("utf-8-sig")
    return raw.decode("cp1252", errors="surrogateescape")


def read_pat(path):
    """Decode a text PAT. Coordinates and grading displacements are in inches."""
    source = read_source(path)
    version = VERSION.search(source)
    try:
        declarations, functions = Parser(source).parse()
        drawing = Drawing(functions)
        drawing.run(declarations)
        drawing.call("main", [])
    except (TypeError, IndexError, KeyError, OverflowError, RecursionError) as error:
        raise PatError(f"invalid PAT drawing: {error}") from error
    return {
        "version": version[1] if version else None,
        "units": "inch",
        "layers": drawing.layers,
        "objects": drawing.objects,
        "groups": drawing.groups,
        "symbols": drawing.symbols,
        "settings": drawing.settings,
    }


def read_mtb(path):
    """Decode a personal measurement table, keeping its unit flag and raw values."""
    rows = read_source(path).splitlines()
    if not rows:
        raise PatError("empty measurement table")
    header = rows[0].split("\t")
    if len(header) != 3:
        raise PatError("expected master code, table name and unit flag")
    master, name, unit_flag = header
    measures = []
    for line, row in enumerate(rows[1:], start=2):
        if not row:
            continue
        fields = row.split("\t")
        if len(fields) != 4:
            raise PatError(f"expected four fields in measurement row {line}")
        label, raw, variable, picture = fields
        try:
            value = float(raw)
        except ValueError as error:
            raise PatError(f"invalid measurement in row {line}") from error
        if not math.isfinite(value):
            raise PatError(f"non-finite measurement in row {line}")
        measures.append({"label": label, "value": value, "variable": variable, "picture": picture})
    return {"master": master, "name": name, "unit_flag": unit_flag, "measurements": measures}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    readers = {".pat": read_pat, ".mtb": read_mtb}
    reader = readers.get(args.file.suffix.lower())
    if reader is None:
        parser.error("expected a .pat or .mtb file")
    try:
        print(json.dumps(reader(args.file), indent=2, allow_nan=False))
    except (PatError, OSError, UnicodeError) as error:
        print(f"{args.file}: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
