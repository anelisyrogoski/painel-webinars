# Agenda de Webinars | IXC Provedor

Página estática com a agenda dos webinars do IXC Provedor (lista e calendário), para consulta do suporte e incorporação no Outline.

Os dados são uma cópia do Painel de Webinars no Claude, atualizada em 27/11/2026. Para editar, use o painel no Claude e publique uma nova versão desta página.

## Arquivo de dados para o site: `webinars.json`

Endereço fixo: https://anelisyrogoski.github.io/painel-webinars/webinars.json

O arquivo é gerado a partir desta página (`python3 gerar_json.py`) e publicado junto com ela a cada atualização da agenda. O painel continua sendo a fonte principal. O arquivo traz só os campos públicos da política dos webinars. Não traz apresentadores, briefing, Jira, links do Drive, alertas nem métricas.

| Campo | Tipo | Observação |
|---|---|---|
| `data` | texto `AAAA-MM-DD` | |
| `horario` | texto `HH:MM` ou `null` | Horário de Brasília (`fuso_horario`) |
| `horario_confirmado` | `true`/`false` | `false` quando o horário ainda pode mudar |
| `titulo` | texto | |
| `plataforma` | texto ou `null` | Ex.: `Zoom`, `YouTube` |
| `publico` | texto ou `null` | Ex.: `Público`, `Apenas clientes` |
| `link_inscricao` | URL ou `null` | Página de inscrição (LP) |
| `link_transmissao` | URL ou `null` | Preenchido antes e durante o evento |
| `link_gravacao` | URL ou `null` | Preenchido quando o webinar está concluído |
| `status` | texto | `Para fazer`, `Concluído` ou `A definir` |

`versao_formato` indica a versão deste formato. Novos campos podem ser acrescentados sem aviso. Renomear ou remover um campo, ou mudar o tipo de um campo, só acontece com aviso prévio ao time do site e com um novo número em `versao_formato`.
