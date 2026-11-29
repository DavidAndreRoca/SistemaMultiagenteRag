"""Datos de demostración (prototipo): un caso limpio por presentación con ``--nuevo``."""

from __future__ import annotations

import pytest

from app.bd import demo
from app.bd.enumeraciones import Rol
from app.casos import servicio as casos
from app.repositorios.contexto import ContextoAcceso
from app.repositorios.unidad import UnidadDeTrabajo
from pruebas.integracion.conftest import Entorno

pytestmark = pytest.mark.integracion


async def test_cada_presentacion_puede_empezar_con_un_caso_limpio(entorno: Entorno) -> None:
    async with entorno.aplicacion.state.fabrica_sesiones() as sesion:
        unidad = UnidadDeTrabajo(sesion)
        await demo.crear_cuenta_investigador(unidad, demo.INVESTIGADOR)
        cuenta = await unidad.autenticacion.cuenta_por_codigo(demo.INVESTIGADOR)
        assert cuenta is not None
        contexto = ContextoAcceso(cuenta.id, Rol.INVESTIGADOR, None)
        await casos.crear_coleccion_cientifica(unidad, contexto, demo.TEMA)
        await unidad.confirmar()
        assert set(await demo.preparar(unidad)) == {"INV-DEMO", "DEMO-01-1"}
        assert set(await demo.preparar(unidad, nuevo=True)) == {"INV-DEMO", "DEMO-02-1"}
        assert set(await demo.preparar(unidad, nuevo=True)) == {"INV-DEMO", "DEMO-03-1"}
        assert set(await demo.preparar(unidad)) == {"INV-DEMO", "DEMO-01-1"}
