# Documentacion oficial BBj: como encontrar la pagina exacta

Base: `https://documentation.basis.cloud/BASISHelp/WebHelp/`

El indice general (`contents/BBj-Documentation-contents.htm`) se arma con JavaScript y no se puede leer con una descarga simple; el indice alfabetico (`contents/BASISHelp-Index.htm`) pesa mas de 10 MB. Por eso se usan los **patrones de URL** de abajo, comprobados el 2026-12-05.

## Cuando consultarla
- Un verbo, funcion, opcion, metodo o evento que no aparece en los programas del usuario ni en [bbj-language.md](./bbj-language.md).
- Un codigo de error que no esta en [bbj-error-codes.md](./bbj-error-codes.md).
- Antes de afirmar que algo "no existe" o "no se puede" en BBj.

Lo que sale de aqui se marca *(sin verificar)* hasta verlo funcionar en el servidor del usuario (BBj 22.14). Revisar en la pagina la seccion **Version History** o "In BBj NN and higher" y compararla con [compatibilidad por version](./version-compatibility.md).

## Patrones de URL
| Que | Patron | Ejemplo |
|---|---|---|
| Verbo (original BBx/PRO/5) | `commands/<verbo>_verb.htm` | `commands/seterr_verb.htm`, `commands/enter_verb.htm`, `commands/read_verb.htm` |
| Funcion (original) | `commands/<funcion>_function.htm` | `commands/str_function.htm`, `commands/cvs_function.htm`, `commands/tcb_function.htm` |
| Diferencias propias de BBj | `commands/bbj-commands/<nombre>_bbj.htm` | `commands/bbj-commands/enter_verb_bbj.htm`, `.../str_function_bbj.htm`, `.../cvs_function_bbj.htm` |
| Pares de verbos | `commands/<a>_<b>_verbs.htm` | `commands/for_next_verbs.htm`, `while_wend_verbs.htm`, `repeat_until_verbs.htm`, `switch_case_swend_verbs.htm` |
| Error N | `usr/Errors/_error_N.htm` | `usr/Errors/_error_43.htm` |
| Lista de errores | `usr/Errors/Errors.htm` | |
| Mnemonicos (lista) | `mnemonic/Alphabetical_Mnemonics.htm` | `mnemonic/sysgui/listadd_mn_add_list_item.htm`, `mnemonic/sysgui/context_mn_set_device_context.htm` |
| Metodos de objetos BBj | `bbjobjects/...` | `bbjobjects/bbjapi/bbjapi.htm`, `bbjobjects/SysGui/bbjcontrol/bbjcontrol_setcallback.htm` |
| Grilla | `gridmethods/bbjgrid/BBjGrid.htm`, `gridmethods/bbjstandardgrid/...` | Casillas de check en BBjStandardGrid |
| Eventos | `events/...` | `events/cellchecked_grid_control_event.htm` |

Algunas paginas no siguen el patron (`commands/if_verb.htm` existe, pero la variante BBj es `bbj-commands/if_then_else_statements_bbj.htm`; `READ RECORD` esta dentro de `read_verb.htm`). Si el patron da 404, abrir la pagina original y seguir su enlace "For BBj-specific information".

## Paginas de conceptos utiles
| Tema | URL relativa |
|---|---|
| Reglas de captura de errores (orden `END=`/`DOM=`/`ERR=`/`SETERR`) | `usr/Language_Concepts/error_trapping_rules.htm` |
| Mascaras numericas | `usr/Language_Concepts/numeric_output.htm` (BBj: `usr/BBj_Enhancements/numeric_output_bbj.htm`) |
| Mascaras de string | `usr/Language_Concepts/string_output_masking.htm` |
| Plantillas de string (`DIM X$:"..."`) | `usr/Language_Concepts/string_templates.htm` (BBj: `usr/BBj_Enhancements/string_templates_bbj.htm`) |
| Campos, registros y listas de E/S | `usr/IO_Concepts/fields_records_and_i_o_lists.htm` |
| Archivos MKEYED | `usr/Files/mkeyed_files.htm` |
| STBL del sistema (`!DATE`, `!LOCALE`, ...) | `usr/stbl_formats.htm`, `usr/BBj_Enhancements/stbl_formats_bbj.htm` |
| Llamar Java desde BBj | `gridctrl/calling_java_from_bbj.htm` |
| SETOPTS (bits de opciones) | `commands/setopts_verb.htm`, `commands/bbj-commands/setopts_verb_bbj.htm` |

## Como consultarla
- Con herramienta de lectura web: pedir la pagina exacta y la pregunta concreta (sintaxis, parametros, version minima).
- Sin herramienta web: pedir al usuario que pegue la seccion o la URL.
- Citar la URL en la propuesta cuando la sintaxis venga de la documentacion y no de un programa del usuario.
