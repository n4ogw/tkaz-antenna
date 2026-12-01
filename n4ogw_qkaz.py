from antennaknobs import AntennaBuilder
from antennaknobs.network import Driven, Load, Network, PortOnWire, Wire, WIRES
import math
from types import MappingProxyType

class Builder(AntennaBuilder):
    label = "qkaz"
    default_params = MappingProxyType(
        {
            "design_freq": 1.83,
            "freq": 1.83,  
            "term_r": 890,
            "height": 3.60,
            "height_cen" : 7.25,
            "length": 54.0,
            "bottom": 2.0,
            "x1": 14.2,
            "wire_type": "22-awg-pvc",
            "ui_params": MappingProxyType(
                {"default_view": "xz",
                 "term_r": {"min": 200.0, "max": 2500.0, "step": 5.0},
                 "height": {"min": 2.0, "max": 15.0, "step": 0.05},
                 "height_cen": {"min": 2.0, "max": 15.0, "step": 0.05},
                 "length": {"min": 20.0, "max": 80.0, "step": 0.1},
                 "bottom": {"min": 0.5, "max": 3.0, "step": 0.1},
                 "x1": {"min": 5.0, "max": 25.0, "step": 0.1},
                 "wire_type": {"enum_options": tuple(sorted(WIRES))},
                 }
            ),
        }
    )

    def build_wires(self):
        eps = 0.02
        
        pt1 =  (self.length/2.0, 0.0, self.bottom+eps)
        pt2 =  (self.length*3.0/8.0, 0.0, self.height + self.bottom)
        pt3 =  (self.x1, eps, self.bottom)
        pt4 =  (0.0, eps, self.bottom)
        pt5 =  (-self.length/8.0, 0.0, self.bottom+self.height_cen)
        pt6 =  (-self.x1, eps, self.bottom)
        pt7 =  (-self.length/2.0, 0.0, self.bottom)
        pt8 =  (-self.length/2.0, 0.0, self.bottom+eps)
        pt9 = (-self.length*3.0/8.0, 0.0, self.height + self.bottom)
        pt10 = (-self.x1, -eps, self.bottom)
        pt11 =  (0.0, -eps, self.bottom)
        pt12 =  (self.length/8.0, 0.0, self.bottom+self.height_cen)
        pt13 =  (self.x1, -eps, self.bottom)
        pt14 =  (self.length/2.0, 0.0, self.bottom)

        return [
            Wire(pt1,pt2),
            Wire(pt2,pt3),
            Wire(pt3,pt4),
            Wire(pt4,pt5),
            Wire(pt5,pt6),
            Wire(pt6,pt7),
            Wire(pt8,pt9),
            Wire(pt9,pt10),
            Wire(pt10,pt11),
            Wire(pt11,pt12),
            Wire(pt12,pt13),
            Wire(pt13,pt14),
            Wire(pt1,pt14,name="feed"),
            Wire(pt7,pt8,name="term"),
        ]
    
    def build_network(self):
        return Network(
            ports={"feed": PortOnWire("feed"), "term": PortOnWire("term")},
            branches=[Load(port="term", r=self.term_r)],
            sources=[Driven(port="feed", voltage=1 + 0j)],
        )
