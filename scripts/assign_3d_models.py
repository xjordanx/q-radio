# Assign 3D models to J3, U5-U7, U9, U12, U14, U26, U33, T3, T4 on the OPEN board.
# Run in the PCB Editor scripting console:  exec(open(r"<repo>\scripts\assign_3d_models.py").read())
# Only the footprints' 3D-model entries change. Does not save the board.
import pcbnew, os
D = "${KIPRJMOD}/praline.3dshapes/"
Z = (0, 0, 0)
FM = (D + "FineMade_FM8625H_DFN-6_1.1x0.7x0.5mm.step", Z, Z)
MX = (D + "Maxscend_MXD8638C_QFN-9_1.15x1.15x0.45mm.step", Z, Z)
TD = (D + "TDK_TFSZ0605_0.65x0.5x0.25mm.step", Z, Z)
MODELS = {  # ref: (file, offset mm, rotation deg)
    "U5": FM, "U6": FM, "U7": FM, "U9": MX, "U12": MX, "U14": MX, "T3": TD, "T4": TD,
    "J3": (D + "TE_2118732-2_Shield_Frame_50.8x38.1x5.08mm.step", Z, (180, 0, 0)),
    "U26": (D + "Nexperia_SOT762-1_DHVQFN-14.step", (-2.191, 1.343, 1.995), (90, 0, 90)),
    "U33": (D + "Nexperia_SOT763-1_DHVQFN-16.step", (-2.596, 1.313, 2.055), (90, 0, 90)),
}
def _run():
    b = pcbnew.GetBoard()
    root = os.path.dirname(b.GetFileName())
    assert os.path.basename(b.GetFileName()) == "q-radio.kicad_pcb", b.GetFileName()
    fps = {r: b.FindFootprintByReference(r) for r in MODELS}
    for r, (f, o, a) in MODELS.items():      # check everything before touching anything
        assert fps[r] is not None, "missing " + r
        assert os.path.isfile(f.replace("${KIPRJMOD}", root)), "missing file " + f
    for r, (f, o, a) in MODELS.items():
        m = pcbnew.FP_3DMODEL()
        m.m_Filename = f
        m.m_Offset = pcbnew.VECTOR3D(*map(float, o))
        m.m_Rotation = pcbnew.VECTOR3D(*map(float, a))
        m.m_Scale = pcbnew.VECTOR3D(1.0, 1.0, 1.0)
        m.m_Show = True
        fps[r].Models().clear()
        fps[r].Add3DModel(m)
    b.SetModified()
    pcbnew.Refresh()
    for r in MODELS:
        print(r, [(m.m_Filename, m.m_Rotation.x, m.m_Offset.x) for m in fps[r].Models()])
    print("ASSIGNED", len(MODELS))
_run()
