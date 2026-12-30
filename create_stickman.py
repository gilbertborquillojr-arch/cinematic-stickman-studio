import bpy
import math

# Clear existing mesh objects
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)

# Colors
BODY = (0.1, 0.1, 0.1, 1.0)
JOINT = (0.9, 0.2, 0.2, 1.0)

def make_mat(name, color):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes['Principled BSDF']
    bsdf.inputs['Base Color'].default_value = color
    return mat

body_mat = make_mat('Body', BODY)
joint_mat = make_mat('Joint', JOINT)

def add_bone(name, start, end, radius=0.04, mat=body_mat):
    dx = end[0]-start[0]; dy = end[1]-start[1]; dz = end[2]-start[2]
    length = math.sqrt(dx*dx+dy*dy+dz*dz)
    bpy.ops.mesh.primitive_cylinder_add(radius=radius, depth=length, location=((start[0]+end[0])/2, (start[1]+end[1])/2, (start[2]+end[2])/2))
    obj = bpy.context.active_object
    obj.name = name
    obj.data.materials.append(mat)
    # align to bone direction
    phi = math.atan2(dy, dx); theta = math.acos(dz/length) if length else 0
    obj.rotation_euler = (math.pi/2-theta, 0, phi)
    return obj

def add_joint(name, pos, radius=0.06):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=radius, location=pos)
    obj = bpy.context.active_object
    obj.name = name
    obj.data.materials.append(joint_mat)
    return obj

# Stickman proportions (meters)
hips = (0, 0, 1.0)
spine_top = (0, 0, 1.45)
head = (0, 0, 1.62)
shoulder_l = (-0.18, 0, 1.42); shoulder_r = (0.18, 0, 1.42)
elbow_l = (-0.38, 0, 1.15); elbow_r = (0.38, 0, 1.15)
hand_l = (-0.50, 0, 0.92); hand_r = (0.50, 0, 0.92)
hip_l = (-0.10, 0, 1.0); hip_r = (0.10, 0, 1.0)
knee_l = (-0.12, 0, 0.55); knee_r = (0.12, 0, 0.55)
foot_l = (-0.14, 0.15, 0.08); foot_r = (0.14, 0.15, 0.08)

# Build
add_joint('pelvis', hips, 0.07)
add_bone('spine', hips, spine_top)
add_joint('chest', spine_top, 0.065)
add_bone('neck', spine_top, head)
add_joint('head_joint', head, 0.11)
add_bone('l_upper_arm', shoulder_l, elbow_l); add_bone('r_upper_arm', shoulder_r, elbow_r)
add_bone('l_forearm', elbow_l, hand_l); add_bone('r_forearm', elbow_r, hand_r)
add_joint('l_hand', hand_l, 0.045); add_joint('r_hand', hand_r, 0.045)
add_bone('l_thigh', hip_l, knee_l); add_bone('r_thigh', hip_r, knee_r)
add_bone('l_shin', knee_l, foot_l); add_bone('r_shin', knee_r, foot_r)
add_joint('l_foot', foot_l, 0.05); add_joint('r_foot', foot_r, 0.05)

# Camera
bpy.ops.object.camera_add(location=(2.2, -3.5, 1.1))
cam = bpy.context.active_object
cam.rotation_euler = (math.radians(78), 0, math.radians(30))
bpy.context.scene.camera = cam

# Light
bpy.ops.object.light_add(type='SUN', location=(2, -2, 4))
print('Stickman created. Select objects in the outliner to pose.')