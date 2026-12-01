# Tradução pt-BR do BrightBean (Ciranda Jurídica, 01/12/2026)

Quem lê a tela: a agência de marketing (todo dia) e o advogado dono do escritório (só aprova posts, pelo portal). Português do Brasil, frase curta, direto, sem enrolação. Tratamento por "você" implícito (imperativo: "Salve", "Escolha"). Nada de travessão (—) nem ponto e vírgula. Sem emoji novo.

## Termos fixos

| Inglês | Português |
| --- | --- |
| Workspace | Escritório |
| Organization | Organização |
| Post | Post |
| Draft / Drafts | Rascunho / Rascunhos |
| Queue | Fila |
| Schedule (verbo) / Scheduled | Agendar / Agendado |
| Publish / Publishing / Published | Publicar / Publicando / Publicado |
| Failed | Falhou |
| Pending Review | Esperando revisão |
| Approve / Approved / Approval(s) | Aprovar / Aprovado / Aprovação(ões) |
| Reject / Rejected | Recusar / Recusado |
| Request changes / Changes requested | Pedir ajuste / Ajuste pedido |
| Client | Cliente |
| Client portal | Portal do cliente |
| Channel / Channels | Conta / Contas (é a conta da rede social) |
| Connect | Conectar |
| Caption | Legenda |
| First comment | Primeiro comentário |
| Media / Media library | Mídia / Biblioteca de mídia |
| Idea / Ideas | Ideia / Ideias |
| Template | Modelo |
| Tag / Tags | Etiqueta / Etiquetas |
| Calendar | Calendário |
| Inbox | Caixa de entrada |
| Analytics | Resultados |
| Member / Team | Membro / Equipe |
| Settings | Configurações |
| Sign in / Log in / Log out / Sign up | Entrar / Entrar / Sair / Criar conta |
| Save / Cancel / Delete / Edit | Salvar / Cancelar / Excluir / Editar |
| Next available | Próximo horário livre |
| Add to Queue | Pôr na fila |
| Proposed publishing | Sugestão de publicação |
| Notes / Internal notes | Notas / Notas da equipe |
| Preview | Prévia |
| Today | Hoje |

Nome de rede social, de marca (BrightBean, Instagram, LinkedIn) e de produto ficam como estão.

## Como marcar (regra técnica, vale pra todo mundo)

- Template: `{% load i18n %}` no topo (depois de `{% extends %}` se houver). Texto curto: `{% translate "Save" %}`. Texto com variável ou HTML dentro: `{% blocktranslate with nome=post.title trimmed %}Delete {{ nome }}?{% endblocktranslate %}`. Plural: `{% blocktranslate count n=total trimmed %}...{% plural %}...{% endblocktranslate %}`.
- Texto dentro de atributo: `placeholder="{% translate 'Search' %}"`.
- Texto dentro de JavaScript ou Alpine no template: `'{{ _("Saving…")|escapejs }}'` ou `{% translate "Saving…" as t_saving %}` e depois `'{{ t_saving|escapejs }}'`. Nunca quebrar aspas.
- Python: `from django.utils.translation import gettext as _` (em view) ou `gettext_lazy as _` (em model, form, choices, nível de módulo).
- Não traduzir: nome de classe CSS, id, valor de `name=`, chave de JSON, valor enviado pro servidor, URL, texto de log, mensagem de exceção que só vai pro log.
- msgid é o texto em inglês exato que ficou na marcação. msgstr é o português.
- Cada grupo escreve só o seu fragmento em `locale/fragmentos/<grupo>.po` (cabeçalho mínimo com `Content-Type: text/plain; charset=UTF-8` e `Plural-Forms: nplurals=2; plural=(n > 1);`). Não mexe em arquivo de outro grupo.
