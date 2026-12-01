from antennaknobs import AntennaBuilder
from antennaknobs.network import Driven, Load, Network, PortOnWire, Wire, WIRES
import math
from types import MappingProxyType

class Builder(AntennaBuilder):
    label = "dkaz"

    default_params = MappingProxyType(
        {
            "design_freq": 1.83,
            "freq": 1.83,  
            "term_r": 1250.0,
            "height": 6.0,
            "length": 20.0,
            "bottom": 2.0,
            "wire_type": "22-awg-pvc",
            "ui_params": MappingProxyType(
                {"default_view": "xz",
                 "term_r": {"min": 200.0, "max": 2500.0, "step": 10.0},
                 "height": {"min": 5.0, "max": 15.0, "step": 0.1},
                 "length": {"min": 10.0, "max": 50.0, "step": 0.1},
                 "bottom": {"min": 0.5, "max": 3.0, "step": 0.1},
                 "wire_type": {"enum_options": tuple(sorted(WIRES))},
                 }
            ),
        }
    )
    
    def build_wires(self):
        eps = 0.01
        
        pt1 =  (self.length*0.5, 0.0, self.bottom+eps)
        pt2 =  (self.length*0.25,0.0, self.bottom+self.height)
        pt3 =  (0.05, 0.0, self.bottom)
        pt4 =  (-self.length*0.5, 0.0, self.bottom)
        pt5 =  (-self.length*0.5, 0.0, self.bottom+eps)
        pt6 =  (-self.length*0.25,0.0, self.bottom+self.height)
        pt7 = (-0.05, 0.0, self.bottom)
        pt8 = (self.length*0.5, 0.0, self.bottom)

        return [
            Wire(pt1,pt2),
            Wire(pt2,pt3),
            Wire(pt3,pt4),
            Wire(pt5,pt6),
            Wire(pt6,pt7),
            Wire(pt7,pt8),
            Wire(pt1,pt8,name="feed"),
            Wire(pt4,pt5,name="term"),
        ]
    
    def build_network(self):
        return Network(
            ports={"feed": PortOnWire("feed"), "term": PortOnWire("term")},
            branches=[Load(port="term", r=self.term_r)],
            sources=[Driven(port="feed", voltage=1 + 0j)],
        )
