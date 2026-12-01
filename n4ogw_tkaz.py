from antennaknobs import AntennaBuilder
from antennaknobs.network import Driven, Load, Network, PortOnWire, Wire, WIRES
import math
from types import MappingProxyType

class Builder(AntennaBuilder):
    label = "tkaz"
    default_params = MappingProxyType(
        {
            "design_freq": 1.83,
            "freq": 1.83,  
            "term_r": 1010,
            "height": 3.50,
            "height_cen": 5.30,
            "length": 36.6,
            "bottom": 2.0,
            "x1": 6.60,
            "wire_type": "22-awg-pvc",
            "ui_params": MappingProxyType(
                {"default_view": "xz",
                 "term_r": {"min": 200.0, "max": 2500.0, "step": 5.0},
                 "height": {"min": 1.0, "max": 15.0, "step": 0.05},
                 "height_cen": {"min": 1.0, "max": 15.0, "step": 0.025},
                 "length": {"min": 10.0, "max": 50.0, "step": 0.1},
                 "bottom": {"min": 0.5, "max": 3.0, "step": 0.1},
                 "x1": {"min": 2.0, "max": 30.0, "step": 0.05},
                 "wire_type": {"enum_options": tuple(sorted(WIRES))},
                 }
            ),
        }
    )

    def build_wires(self):
        eps = 0.02
        
        pt1 =  (self.length/2.0, 0.0, self.bottom+eps)
        pt2 =  (self.x1+(self.length/2.0-self.x1)/2, 0.0, self.height + self.bottom)
        pt3 =  (self.x1, 0.0, self.bottom+eps)
        pt4 =  (-self.x1, 0.0, self.bottom+eps)
        pt5 =  (-(self.length/2.0-self.x1)/2-self.x1, 0.0, self.height + self.bottom)
        pt6 = (-self.length/2.0, 0.0, self.bottom+eps)
        pt7 = (-self.length/2.0, 0.0, self.bottom)
        pt8 = (-self.x1, eps, self.bottom)
        pt9 = (0.0, 0.0, self.height_cen + self.bottom)
        pt10 = (self.x1, eps, self.bottom)
        pt11 = (self.length/2.0, 0.0, self.bottom)

        return [
            Wire(pt1,pt2),
            Wire(pt2,pt3),
            Wire(pt3,pt4),
            Wire(pt4,pt5),
            Wire(pt5,pt6),
            Wire(pt7,pt8),
            Wire(pt8,pt9),
            Wire(pt9,pt10),
            Wire(pt10,pt11),
            Wire(pt1,pt11,name="feed"),
            Wire(pt6,pt7,name="term"),
        ]
    
    def build_network(self):
        return Network(
            ports={"feed": PortOnWire("feed"), "term": PortOnWire("term")},
            branches=[Load(port="term", r=self.term_r)],
            sources=[Driven(port="feed", voltage=1 + 0j)],
        )
