from pathlib import Path

from kicad_monkey import KiCadDesign

design = KiCadDesign.from_project_file("C:/ECAD/Designs/QRadio/q-radio.kicad_pro")

out_dir = Path("build/svg")
out_dir.mkdir(parents=True, exist_ok=True)

svg = design.to_pcb_svg(
    layers=["Edge.Cuts", "F.SilkS", "F.Mask", "F.Cu", "In1.GND.Cu", "In2.PWR.Cu", "In3.Cu", "In4.GND.Cu", "B.Cu", "B.Mask", "B.SilkS"],
    profile="enriched",
)
(out_dir / "front-copper.svg").write_text(svg, encoding="utf-8")