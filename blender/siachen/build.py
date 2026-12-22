from shot import *
print('BUILT',[bool(A.S.suit.modifiers.get('cache')) for A in AC]);bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(sys.argv[1]),compress=True)
