#!/usr/bin/env python3
"""Check the exported LED netlist and the separate CAN design contract."""
import argparse
import json
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent
def check_contract():
    contract = json.loads((ROOT / "can-node" / "design-contract.json").read_text())
    endpoints = {}
    for name, pins in contract["networks"].items():
        assert len(pins) >= 2, (name, pins)
        for pin in pins:
            ref, terminal = pin.split(".", 1)
            assert ref in contract["components"], pin
            assert terminal, pin
            assert pin not in endpoints, (pin, name, endpoints.get(pin))
            endpoints[pin] = name
    expected = {
        "J1.1": "VIN", "J1.2": "GND", "J1.3": "CANH", "J1.4": "CANL",
        "J2.1": "RELAY_COM", "J2.2": "RELAY_NO",
        "J3.1": "3V3", "J3.2": "SWDIO", "J3.3": "SWCLK", "J3.4": "GND", "J3.5": "NRST",
        "J4.1": "ADC_NTC1", "J4.2": "GND", "J4.3": "ADC_NTC2", "J4.4": "GND",
        "U1.33": "CAN_TX", "U1.32": "CAN_RX", "U1.18": "ADC_NTC1", "U1.19": "ADC_NTC2",
        "U1.41": "LED_RUN", "U1.42": "RELAY_EN", "U1.34": "SWDIO", "U1.37": "SWCLK",
        "U2.1": "CAN_TX", "U2.2": "GND", "U2.3": "5V", "U2.4": "CAN_RX",
        "U2.5": "3V3", "U2.6": "CANL", "U2.7": "CANH", "U2.8": "CAN_S", "R9.1": "CAN_S", "R9.2": "GND",
        "R6.1": "CANH", "R6.2": "CANL", "D2.K": "5V", "D2.A": "RELAY_COIL_LOW",
    }
    for endpoint, net in expected.items():
        assert endpoints.get(endpoint) == net, (endpoint, endpoints.get(endpoint), net)
    assert contract["components"]["R6"]["dnp"] is True
    assert contract["status"] == "design-contract-only"
    print(f"CAN contract: {len(contract['networks'])} nets, {len(endpoints)} endpoints; not an exported CAD netlist.")

def check_netlist(path, example):
    expected = json.loads((ROOT / example / "expected-nets.json").read_text())
    actual = {}
    for net in ET.parse(path).findall("./nets/net"):
        name = net.attrib["name"].lstrip("/")
        nodes = {(n.attrib["ref"], n.attrib["pin"]) for n in net.findall("node")}
        actual[name] = nodes
    assert actual == {name: {tuple(p) for p in nodes} for name, nodes in expected.items()}, (actual, expected)
    print(f"{example}: all exported net names and endpoints match the design.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--led-netlist", type=Path)
    parser.add_argument("--can-interface-netlist", type=Path)
    args = parser.parse_args()
    check_contract()
    if args.led_netlist:
        check_netlist(args.led_netlist, "led-practice")
    if args.can_interface_netlist:
        check_netlist(args.can_interface_netlist, "can-interface")
