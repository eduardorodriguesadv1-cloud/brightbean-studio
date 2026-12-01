"""Telas de contas sociais em português (Ciranda, 01/12/2026, pedido de Eduardo).

A suíte roda em inglês (config.settings.test). Aqui o idioma é forçado pra pt-br
só no teste, pra provar que os templates passam pelo gettext.
"""

import pathlib

import pytest
from django.urls import reverse
from django.utils import translation

MO = pathlib.Path(__file__).resolve().parents[3] / "locale/pt_BR/LC_MESSAGES/django.mo"


@pytest.fixture
def workspace(db, organization):
    from apps.workspaces.models import Workspace

    return Workspace.objects.create(name="Test WS", organization=organization)


@pytest.fixture
def authenticated_client(client, user, organization, workspace):
    from apps.members.models import OrgMembership, WorkspaceMembership

    OrgMembership.objects.create(user=user, organization=organization, org_role="owner")
    WorkspaceMembership.objects.create(user=user, workspace=workspace, workspace_role="manager")
    client.force_login(user)
    return client


def _pagina(client, nome, workspace, settings):
    settings.LANGUAGE_CODE = "pt-br"
    with translation.override("pt-br"):
        return client.get(reverse(nome, kwargs={"workspace_id": workspace.id})).content.decode()


@pytest.mark.django_db
def test_grade_de_conectar_sai_em_portugues(authenticated_client, workspace, settings):
    body = _pagina(authenticated_client, "social_accounts:connect", workspace, settings)
    assert "Conectar uma rede" in body
    assert "Não configurada" in body
    assert "Voltar para contas" in body
    for ingles in ("Connect a Platform", "Not Configured", "Back to Social Accounts"):
        assert ingles not in body


@pytest.mark.django_db
def test_lista_de_contas_sai_em_portugues(authenticated_client, workspace, settings):
    body = _pagina(authenticated_client, "social_accounts:list", workspace, settings)
    assert "Social Accounts" not in body


def test_fragmento_de_contas_entrou_no_mo():
    assert b"Back to Social Accounts" in MO.read_bytes()


@pytest.mark.django_db
def test_cartao_da_conta_leva_o_nome_pro_texto_traduzido(authenticated_client, workspace, settings):
    from apps.social_accounts.models import SocialAccount

    SocialAccount.objects.create(
        workspace=workspace,
        platform="pinterest",
        account_platform_id="pinterest-1",
        account_name="Escritório Teste",
        account_handle="escritorioteste",
        oauth_access_token="token",
        connection_status=SocialAccount.ConnectionStatus.CONNECTED,
    )
    body = _pagina(authenticated_client, "social_accounts:list", workspace, settings)
    assert "Desconectar <strong>Escritório Teste</strong>?" in body
    assert "1 conta conectada." in body
    assert "nas configurações do Pinterest." in body


@pytest.mark.django_db
def test_grade_de_postagem_mostra_os_dias_em_portugues(authenticated_client, workspace, settings):
    from apps.social_accounts.models import SocialAccount

    SocialAccount.objects.create(
        workspace=workspace,
        platform="instagram_login",
        account_platform_id="ig-1",
        account_name="Escritório Teste",
        oauth_access_token="token",
        connection_status=SocialAccount.ConnectionStatus.CONNECTED,
    )
    body = _pagina(authenticated_client, "social_accounts:list", workspace, settings)
    for dia in ("Dom", "Seg", "Ter", "Qua", "Qui", "Sex", "Sáb"):
        assert f">{dia}<" in body.replace(" ", "").replace("\n", "")
    assert ">Sun<" not in body.replace(" ", "").replace("\n", "")


@pytest.mark.django_db
def test_aviso_de_desconectar_fala_de_contas_e_do_brightbean(authenticated_client, workspace, settings):
    """Channel no BrightBean é a conta, e o apagado sai só do BrightBean (revisão final, 01/12)."""
    from apps.social_accounts.models import SocialAccount

    SocialAccount.objects.create(
        workspace=workspace,
        platform="instagram_login",
        account_platform_id="ig-2",
        account_name="Escritório Teste",
        oauth_access_token="token",
        connection_status=SocialAccount.ConnectionStatus.CONNECTED,
    )
    body = " ".join(_pagina(authenticated_client, "social_accounts:list", workspace, settings).split())
    assert "feitos só pra esta conta são apagados do BrightBean." in body
    assert "Os posts que também foram pra outras contas ficam." in body
    assert "outras redes" not in body
