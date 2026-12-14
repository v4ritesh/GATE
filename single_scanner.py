#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import argparse
from pathlib import Path

import opengate as gate
from opengate.geometry.utility import get_circular_repetition, get_grid_repetition

SCANNERS = {
    "1": {
        "key": "brainScanner",
        "inner_radius": 144,
        "outer_radius": 200,
        "height": 330,
        "translation_z": -1065,
        "module_name": "Bmodule_1",
        "module_count": 12,
        "module_radius": 164.6,
        "module_size": [40.9, 75.2, 330],
        "crystal_name": "Bcrystal_1",
        "crystal_size": [40.8, 75.1, 330],
        "crystal_count_z": 1,
        "crystal_spacing_z": 0,
        "layers": [
            {
                "name": "Blayer_1",
                "offset": [-11.3, 0, 0],
                "size": [18, 4, 3],
                "count": [1, 16, 110],
                "spacing": [0, 4.6, 3],
                "color": [1, 0, 1],
                "visibility": "layer_1",
            },
            {
                "name": "Blayer_2",
                "offset": [11.3, 0, 0],
                "size": [18, 4, 3],
                "count": [1, 16, 110],
                "spacing": [0, 4.6, 3],
                "color": [0, 1, 0],
                "visibility": "layer_2",
            },
            {
                "name": "Blayer_3",
                "offset": [0, 0, 0],
                "size": [4, 75, 4],
                "count": [1, 1, 75],
                "spacing": [0, 0, 4.4],
                "color": [0, 0, 1],
                "visibility": "layer_3",
            },
        ],
    },
    "2": {
        "key": "layers_60",
        "inner_radius": 414,
        "outer_radius": 510,
        "height": 2460,
        "translation_z": 340,
        "module_name": "module_60cm",
        "module_count": 24,
        "module_radius": 448.099,
        "module_size": [66.9, 108.3, 2460],
        "crystal_name": "crystal_60cm",
        "crystal_size": [66.8, 108.3, 600],
        "crystal_count_z": 4,
        "crystal_spacing_z": 620,
        "layers": [
            {
                "name": "layer_1_60cm",
                "offset": [-18.3, 0, 0],
                "size": [30, 6, 600],
                "count": [1, 16, 1],
                "spacing": [0, 6.6, 0],
                "color": [1, 0, 1],
                "visibility": "layer_1",
            },
            {
                "name": "layer_2_60cm",
                "offset": [18.3, 0, 0],
                "size": [30, 6, 600],
                "count": [1, 16, 1],
                "spacing": [0, 6.6, 0],
                "color": [0, 1, 0],
                "visibility": "layer_2",
            },
            {
                "name": "layer_3_60cm",
                "offset": [0, 0, 0],
                "size": [6, 108, 6],
                "count": [1, 1, 90],
                "spacing": [0, 0, 6.4],
                "color": [0, 0, 1],
                "visibility": "layer_3",
            },
        ],
    },
    "3": {
        "key": "layers_33",
        "inner_radius": 414,
        "outer_radius": 510,
        "height": 680,
        "translation_z": 0,
        "module_name": "module_33cm",
        "module_count": 24,
        "module_radius": 446.599,
        "module_size": [63.9, 108.3, 680],
        "crystal_name": "crystal_33cm",
        "crystal_size": [63.8, 108.3, 330],
        "crystal_count_z": 2,
        "crystal_spacing_z": 350,
        "layers": [
            {
                "name": "layer_1_33cm",
                "offset": [-16.8, 0, 0],
                "size": [30, 6, 3],
                "count": [1, 16, 110],
                "spacing": [0, 6.6, 3],
                "color": [1, 0, 1],
                "visibility": "layer_1",
            },
            {
                "name": "layer_2_33cm",
                "offset": [16.8, 0, 0],
                "size": [30, 6, 3],
                "count": [1, 16, 110],
                "spacing": [0, 6.6, 3],
                "color": [0, 1, 0],
                "visibility": "layer_2",
            },
            {
                "name": "layer_3_33cm",
                "offset": [0, 0, 0],
                "size": [3, 108, 6],
                "count": [1, 1, 50],
                "spacing": [0, 0, 6.4],
                "color": [0, 0, 1],
                "visibility": "layer_3",
            },
        ],
    },
}

SHOW = {
    "outer_boundaries": True,
    "modules": True,
    "crystals": True,
    "layer_1": True,
    "layer_2": True,
    "layer_3": True,
}

# Collapse repeated sensitive cells to one bounding box while visualizing.
VISUALIZATION_DETAIL = "envelope"  # "envelope" or "full"
WRITE_HITS = True


def add_detector_system(sim, config):
    mm = gate.g4_units.mm

    scanner = sim.add_volume("Tubs", config["key"])
    scanner.rmin = config["inner_radius"] * mm
    scanner.rmax = config["outer_radius"] * mm
    scanner.dz = config["height"] * mm / 2
    scanner.translation = [0, 0, config["translation_z"] * mm]
    scanner.material = "Air"
    scanner.color = [0.85, 0.85, 0.85, int(SHOW["outer_boundaries"])]

    module = sim.add_volume("Box", config["module_name"])
    module.mother = scanner.name
    module.size = [dimension * mm for dimension in config["module_size"]]
    module.translation, module.rotation = get_circular_repetition(
        config["module_count"],
        [config["module_radius"] * mm, 0, 0],
        axis=[0, 0, 1],
    )
    module.material = "Air"
    module.color = [0.1, 0.75, 0.9, int(SHOW["modules"])]

    crystal = sim.add_volume("Box", config["crystal_name"])
    crystal.mother = module.name
    crystal.size = [dimension * mm for dimension in config["crystal_size"]]
    crystal.translation = get_grid_repetition(
        [1, 1, config["crystal_count_z"]],
        [0, 0, config["crystal_spacing_z"] * mm],
    )
    crystal.material = "Air"
    crystal.color = [0.9, 0.9, 0.9, int(SHOW["crystals"])]

    layers = []
    for layer in config["layers"]:
        for axis in range(3):
            layer_span = layer["size"][axis] + (
                layer["count"][axis] - 1
            ) * layer["spacing"][axis]
            if (
                abs(layer["offset"][axis]) + layer_span / 2
                > config["crystal_size"][axis] / 2
            ):
                raise ValueError(
                    f"{layer['name']} extends beyond {crystal.name} on axis {axis}"
                )

        volume = sim.add_volume("Box", layer["name"])
        volume.mother = crystal.name
        offset = [dimension * mm for dimension in layer["offset"]]
        if sim.visu and VISUALIZATION_DETAIL == "envelope":
            volume.size = [
                (
                    layer["size"][axis]
                    + (layer["count"][axis] - 1) * layer["spacing"][axis]
                )
                * mm
                for axis in range(3)
            ]
            volume.translation = offset
        else:
            if sim.visu and VISUALIZATION_DETAIL != "full":
                raise ValueError(
                    "VISUALIZATION_DETAIL must be 'envelope' or 'full'"
                )
            volume.size = [dimension * mm for dimension in layer["size"]]
            positions = get_grid_repetition(
                layer["count"], [dimension * mm for dimension in layer["spacing"]]
            )
            volume.translation = [
                [position[axis] + offset[axis] for axis in range(3)]
                for position in positions
            ]
        volume.material = "EJ230"
        volume.color = [*layer["color"], int(SHOW[layer["visibility"]])]
        layers.append(volume)

    return layers


def add_layer_digitizers(sim, layers, output_filename, write_hits):
    for layer in layers:
        hits = sim.add_actor("DigitizerHitsCollectionActor", f"Hits_{layer.name}")
        hits.attached_to = layer.name
        hits.authorize_repeated_volumes = True
        hits.output_filename = output_filename if write_hits else None
        # Gamma Compton steps can deposit no energy but are required for track classification.
        hits.keep_zero_edep = False
        hits.attributes = [
            "EventID",
            "RunID",
            "ThreadID",
            "TrackID",
            "ParentID",
            "PostPosition",
            "TotalEnergyDeposit",
            "GlobalTime",
            "PreDirection",
            "PostDirection",
            "PreStepUniqueVolumeID",
            "ProcessDefinedStep",
            "UnscatteredPrimaryFlag"
        ]

        singles = sim.add_actor("DigitizerAdderActor", f"Singles_{layer.name}")
        singles.attached_to = layer.name
        singles.authorize_repeated_volumes = True
        singles.group_volume = layer.name
        singles.input_digi_collection = hits.name
        singles.policy = "EnergyWinnerPosition"
        singles.attributes = [
            "EventID",
            "RunID",
            "ThreadID",
            "TrackID",
            "ParentID",
            "PostPosition",
            "TotalEnergyDeposit",
            "GlobalTime",
            "PreDirection",
            "PostDirection"
        ]
        singles.output_filename = output_filename


def parse_args():
    parser = argparse.ArgumentParser(
        description=(
            "Run one or more JPET scanner geometries and write their singles "
            "to a ROOT file."
        )
    )
    parser.add_argument(
        "scanner",
        choices=["1", "2", "3", "1+2", "1+3", "2+3", "1+2+3"],
        help="scanner geometry selection, for example 1, 1+2, or 1+3",
    )
    parser.add_argument(
        "output",
        type=Path,
        help="output ROOT filename, for example output.root",
    )
    parser.add_argument(
        "visualization",
        nargs="?",
        choices=["vis"],
        help="enable visualization and run 10 events",
    )
    args = parser.parse_args()
    if args.output.suffix.lower() != ".root":
        parser.error("output filename must end in .root")
    return args


def main():
    args = parse_args()
    scanner_ids = args.scanner.split("+")
    show_visualization = args.visualization == "vis"
    output_path = args.output.expanduser().resolve()

    sim = gate.Simulation()
    sim.visu = show_visualization
    if show_visualization:
        sim.visu_type = "vrml"
        sim.visu_commands_vrml = [
            *sim.visu_commands_vrml,
            "/vis/scene/add/axes 0 0 0 10 cm",
        ]
    sim.number_of_threads = 2
    sim.progress_bar = True
    sim.output_dir = str(output_path.parent)
    Path(sim.output_dir).mkdir(parents=True, exist_ok=True)

    mm = gate.g4_units.mm
    sec = gate.g4_units.s
    Bq = gate.g4_units.Bq
    keV = gate.g4_units.keV

    world = sim.world
    world.size = [2000 * mm, 2000 * mm, 2000 * mm]
    world.material = "Air"

    #annihilation_medium = sim.add_volume("Tubs", "annihilation_medium")
    #annihilation_medium.rmin = 0
    #annihilation_medium.rmax = 10 * mm
    #annihilation_medium.dz = 10 * mm
    #annihilation_medium.translation = [0, 0, 0]
    #annihilation_medium.material = "G4_WATER"
    #annihilation_medium.color = [0.2, 0.6, 1.0, 0.25]

    material_database = (
        Path(__file__).resolve().parent / "GateMaterials.db"
    )
    sim.volume_manager.add_material_database(str(material_database))

    for scanner_id in scanner_ids:
        layers = add_detector_system(sim, SCANNERS[scanner_id])
        add_layer_digitizers(sim, layers, output_path.name, WRITE_HITS)

    r'''
    source = sim.add_source("GenericSource", "pointSource")
    source.particle = "back_to_back"
    if show_visualization:
        source.n = 10
    else:
        source.activity = 1_000_000 * Bq
    source.position.type = "point"
    source.position.translation = [0, 0, 0]
    source.direction.type = "iso"
    # This is the positron's kinetic energy; annihilation photons are generated by Geant4.
    source.energy.mono = 511 * keV
    '''

    source = sim.add_source("GenericSource", "pointSource")
    source.particle = "e+"
    if show_visualization:
        source.n = 10
    else:
        # Keep the requested total source activity fixed across worker threads.
        source.activity = 1_000_000 * Bq
    source.position.type = "point"
    source.position.translation = [0, 0, 0]
    source.direction.type = "iso"
    source.energy.mono = 1 * keV
    
    sim.physics_manager.physics_list_name = "G4EmLivermorePolarizedPhysics"

    sim.g4_commands_before_init.extend([
    "/process/em/Polarisation true",
    "/process/em/QuantumEntanglement false",
    ])

    stats = sim.add_actor("SimulationStatisticsActor", "simStat")
    stats.track_types_flag = True
    stats.output_filename = "simulation_statistics.txt"

    sim.run_timing_intervals = [[0, 15 * sec]]
    sim.run()

if __name__ == "__main__":
    main()