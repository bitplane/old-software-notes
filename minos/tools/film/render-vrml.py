"""Open the exported VRML meshes in Blender and render a readback image."""
from pathlib import Path
import re
import sys

import bpy
from mathutils import Vector

source, picture = map(Path, sys.argv[sys.argv.index('--') + 1:])
text = source.read_text()
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
meshes = re.findall(r'point\s*\[([^\]]+)\]', text)
indices = re.findall(r'coordIndex\s*\[([^\]]+)\]', text)
colors = re.findall(r'diffuseColor ([^\r\n]+)', text)
for name, coords, faces, color in zip(('New foot', 'Old post'), meshes, indices, colors):
    vertices = [tuple(float(v) / 1000 for v in xyz.split()) for xyz in coords.split(',') if xyz.strip()]
    triangles = [list(map(int, re.findall(r'\d+', face))) for face in faces.split('-1') if re.search(r'\d', face)]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], triangles)
    mesh.update()
    timber = bpy.data.objects.new(name, mesh)
    timber.color = (*map(float, color.split()), 1)
    scene.collection.objects.link(timber)

camera_data = bpy.data.cameras.new('Readback camera')
camera = bpy.data.objects.new('Readback camera', camera_data)
scene.collection.objects.link(camera)
target = Vector((.05, .16, 0))
camera.location = target + Vector((1.6, -1.8, 1.35))
camera.rotation_euler = (target - camera.location).to_track_quat('-Z', 'Y').to_euler()
camera_data.type = 'ORTHO'
camera_data.ortho_scale = 1.24
scene.camera = camera
scene.render.engine = 'BLENDER_WORKBENCH'
scene.display.shading.light = 'STUDIO'
scene.display.shading.color_type = 'OBJECT'
scene.display.shading.show_cavity = True
scene.display.shading.cavity_type = 'BOTH'
scene.display.shading.background_type = 'WORLD'
scene.world = bpy.data.worlds.new('Readback background')
scene.world.color = (.82, .82, .82)
scene.render.resolution_x = 1040
scene.render.resolution_y = 900
scene.render.resolution_percentage = 100
scene.render.filepath = str(picture.resolve())
bpy.ops.render.render(write_still=True)
