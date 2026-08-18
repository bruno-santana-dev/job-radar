"""Especificação executável do perfil nacional de Governança de TI."""

import pytest

from core.config import KEYWORDS_CARGO_FORTE, TERMOS_BUSCA
from core.job import Job
from core.perfis import PERFIL_BR


def _vaga(titulo, local, modalidade):
    return Job(
        titulo=titulo, empresa="Empresa Teste", local=local,
        link=f"https://exemplo.com/{abs(hash((titulo, local, modalidade)))}",
        site="Teste", modalidade=modalidade,
    )


@pytest.mark.parametrize("modalidade", ["Híbrido", "Presencial", "Remoto"])
@pytest.mark.parametrize("local", [
    "São Paulo - SP", "Campinas, SP", "Barueri/SP", "Santos – SP",
    "Ribeirão Preto (SP)",
])
def test_aceita_vagas_em_todo_estado_de_sao_paulo(local, modalidade):
    assert _vaga("IT Governance Manager", local, modalidade).combina_com(PERFIL_BR.regras)


@pytest.mark.parametrize("modalidade", ["Híbrido", "Presencial", "Remoto"])
@pytest.mark.parametrize("local", [
    "Rio de Janeiro - RJ", "Recife, PE", "Belo Horizonte/MG",
    "Curitiba – PR", "Remote - United States",
])
def test_rejeita_vagas_fora_do_estado_de_sao_paulo(local, modalidade):
    assert not _vaga("IT Governance Manager", local, modalidade).combina_com(PERFIL_BR.regras)


@pytest.mark.parametrize("titulo", KEYWORDS_CARGO_FORTE)
def test_todos_os_cargos_parametrizados_sao_aceitos(titulo):
    assert _vaga(titulo, "São Paulo - SP", "Híbrido").combina_com(PERFIL_BR.regras)


@pytest.mark.parametrize("titulo", [
    "Analista de Dados", "Desenvolvedor Python", "Gerente Financeiro",
    "Business Analyst", "Vendedor Externo",
])
def test_rejeita_cargos_fora_do_novo_perfil(titulo):
    assert not _vaga(titulo, "São Paulo - SP", "Presencial").combina_com(PERFIL_BR.regras)


def test_consultas_linkedin_estao_separadas_por_eixo():
    assert len(TERMOS_BUSCA) == 8
    assert all(termo.startswith("(") and " OR " in termo for termo in TERMOS_BUSCA)
