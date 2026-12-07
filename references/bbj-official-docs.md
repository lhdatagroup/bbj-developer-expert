# Documentacion oficial BBj: como encontrar la pagina exacta

Base: `https://documentation.basis.cloud/BASISHelp/WebHelp/`

El indice general (`contents/BBj-Documentation-contents.htm`) se arma con JavaScript y no se puede leer con una descarga simple; el indice alfabetico (`contents/BASISHelp-Index.htm`) pesa mas de 10 MB. Dos caminos, comprobados el 2026-12-06:

1. **Herramienta `tools/bbj_doc.py`** (solo biblioteca estandar de Python):
   - `python3 tools/bbj_doc.py buscar sortByColumn` busca en los titulos del indice (lo lee de `Data/Tocs/basishelp.js` y `basishelp_Chunk0..4.js`, ~1300 paginas, y lo guarda en `~/.cache/bbj-doc/`).
   - `python3 tools/bbj_doc.py pagina commands/bbj-commands/call_verb_bbj.htm` baja la pagina y la muestra como texto, con su URL para citar.
   - El indice **no trae todas las paginas** (faltan, por ejemplo, los metodos sueltos de cada objeto): abrir la pagina del objeto y seguir sus enlaces.
2. **Patrones de URL** de abajo.

## Notes for Agents (leer primero)
BASIS publica una seccion de reglas pensadas para asistentes de codigo, con ejemplos validados con el compilador (`bbjcpl -N`, BBj 26.03). Base `agentnotes/`:
| Pagina | Tema | Resumido en |
|---|---|---|
| `control_flow_in_bbj.htm` | Pila FOR/GOSUB/WHILE, FOR corre una vez, WHILE, REPEAT, BREAK/CONTINUE en SWITCH, EXITTO, SWITCH, IF multilinea sin `ELSE IF`, ON GOTO | [lenguaje](./bbj-language.md) secciones 1-4 y 13 |
| `statement_structure.htm` | `;` y `REM`, funciones no son sentencias, etiquetas de `ERR=` deben existir, `FID()` es string | seccion 13 |
| `strings_a_dollar_and_a_bang.htm` | `a$` cuenta bytes, `a!` caracteres; verbos de entrada solo llenan `$` | seccion 8 |
| `object_and_numeric_variables.htm` | Sufijos, `DECLARE` uno por sentencia, metodos solo en objetos | seccion 10 |
| `bbjapi_classes_need_no_use.htm` | Clases BBj sin `USE`; `USE` solo para Java o `::archivo.bbj::` | seccion 10 |
| `one_event_style_per_program.htm` | No mezclar `PROCESS_EVENTS` y `READ RECORD` | seccion 12 |
| `hot_keys_in_control_text.htm` | `&` tecla rapida, `&&` literal | seccion 12 |
| `modern_bbj_for_new_code.htm` | Estilo recomendado para codigo nuevo (no obliga en codigo existente) | seccion 14 |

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
| Metodo de grilla estandar | `gridmethods/bbjstandardgrid/bbjstandardgrid_<metodo en minusculas>.htm` | `.../bbjstandardgrid_sortbycolumn.htm`, `.../bbjstandardgrid_getrowmodelindexfromviewindex.htm` |
| Objeto de evento BBj | `bbjevents/gridevents/<evento en minusculas>.htm` | `bbjevents/gridevents/bbjgridmouseupevent.htm` (metodos `getRow()`, `getColumn()`...) |
| Listas alfabeticas | `commands/Alphabetical_Verbs.htm`, `commands/Alphabetical_Functions.htm`, `commands/variables/Alphabetical_Variables.htm` | enlazan a cada verbo/funcion |
| Que cambia BBj | `commands/bbj-commands/BBj_Modified_Verbs.htm`, `BBj_Modified_Functions.htm`, `BBj_New_Verbs.htm`, `BBj_New_Functions.htm` | si un verbo no esta ahi, vale la pagina PRO/5 |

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
| Etiquetas simbolicas `ERR=*NEXT`, `*PROCEED`, `*SAME`... | `usr/BBj_Enhancements/err_dom_end_syntax.htm` |
| Errores nuevos o cambiados en BBj (80-82, 92, 202-253) | `usr/Errors/_error_changes_in_bbj.htm` |
| Diferencias BBj vs BBx/PRO/5 (grilla, IF, `REM`, palabras reservadas) | `usr/BBj_Enhancements/bbj_bbx_differences.htm`, `usr/BBj_Enhancements/miscellaneous_language_changes_for_bbj.htm` |
| Bytes vs caracteres (UTF-8) | `usr/BBj_Enhancements/character_encoding_bbj.htm` |
| Redondeo y precision | `usr/Language_Concepts/rounding.htm`, `commands/precision_verb.htm`, `commands/round_function.htm` |
| Verificacion de `INPUT` (`"X"=linea`, `LEN=`) | `usr/Language_Concepts/string_input.htm` |
| Subcadenas | `usr/Language_Concepts/substrings.htm` |
| Puntero, `KEY()`, `FIND`, `EXTRACT`, `REMOVE`, `LOCK` | `usr/Files/accessing_files_positioning_the_pointer.htm`, `usr/Files/locking_records_extract.htm`, `usr/Files/removing_records.htm`, `usr/Files/locking_files_lock.htm` |
| Teclas de funcion en consola de caracteres (`'FL'`, `'EL'`) | `usr/BBj_Enhancements/function_and_edit_keys_for_bbj_character_devices.htm` |
| Grilla: modelo vs vista al ordenar | `gridmethods/bbjstandardgrid/bbjstandardgrid_sortbycolumn.htm` |

## Como consultarla
- Con herramienta de lectura web: pedir la pagina exacta y la pregunta concreta (sintaxis, parametros, version minima).
- Sin herramienta web: pedir al usuario que pegue la seccion o la URL.
- Citar la URL en la propuesta cuando la sintaxis venga de la documentacion y no de un programa del usuario.
