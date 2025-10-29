from core.config import Config
from core.element_factory import ElementFactory
from models.loads import build_total_load
from modules.assembler import assemble_global_stiffness

import numpy as np

from modules.solver import run_solver

from modules.postprocess import (
    compute_coordinates,
    complete_distributed_loads,
    compute_section_constants,
    build_diagrams,
)
from modules.plotter import plot_all

cfg = Config()

cfg.update(
    E=[2000, 2000],
    I=[0.0251, 0.025],
    l=[6, 3],
    cargasDistri=[[1, 1500, 1500]],
    apoyos=[[1, 1, 0], [3, 1, 0]]
)

# config.update(E=[2500, 2500, 2500, 2500], cargasPuntual=[[2, 50, 0]])

# Crear elementos vía Factory Method
elements = ElementFactory.create_beam_elements(cfg.E, cfg.I, cfg.l)

# Ensamblar Kglobal y grados de libertad
Kglobal, grados_libertad, Numero_grados_libertad = assemble_global_stiffness(elements)

Fdistribuida, Fpuntual, F = build_total_load(cfg, grados_libertad)

U, Ured, Reacciones, gdl_restringidos = run_solver(cfg, Kglobal, F)

coordenadas = compute_coordinates(cfg.l)
cargasDistriAll = complete_distributed_loads(cfg, len(cfg.l))
constantes = compute_section_constants(cfg.E, cfg.I, cfg.l, grados_libertad, U, cargasDistriAll, coordenadas)

diags = build_diagrams(cfg.l, coordenadas, constantes, cfg)
xTotal = diags["xTotal"]
Vtotal = diags["Vtotal"]
Mtotal = diags["Mtotal"]
Dtotal = diags["Dtotal"]
matrizVMtramo = diags["matrizVMtramo"]
XMmax = diags["XMmax"]
Mmax = diags["Mmax"]

# GRÁFICOS
plot_all(
    coordenadas=coordenadas,
    apoyos=cfg.apoyos,
    cargasDistri=cfg.cargasDistribuida,
    xTotal=xTotal,
    Vtotal=Vtotal,
    Mtotal=Mtotal,
    Dtotal=Dtotal,
    matrizVMtramo=matrizVMtramo,
    XMmax=XMmax,
    Mmax=Mmax,
    l=cfg.l
)
