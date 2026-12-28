# Migrering 1.5.0 → 1.7.1

Bas: commit 9a050b333560d63230c51c643d88c5451d443829. Ursprungliga 1.5-kontroller och två distributionsbyggen passerade före ändring. Originalmotorns självtest passerade (63 filer, SHA-256, installation och sex runtimebyggen).

En Skill eftersom ett enda sammanhållet arbetsflöde hanterar motiv, ålder, format, prompt och bild. Originalinstruktionen är intakt, med ett uttryckligt tillägg för värdar utan bildverktyg. Alla tre kunskapsguider, åtta konversationsstartare och exempel bevaras. Exempelfilen flyttas in i Knowledge för distribution till samtliga runtimes.

Historiska 1.5-kontrakt och rapporter finns i docs/history och beskriver den tidigare versionen, inte dagens byggkontrakt. De gamla fem 1.5-validatorerna ersätts av kanoniska validatorer och projektspecifikt regressionstest; deras versionshårdkodning är inte längre giltig. Duplicerad legacy-instruktion och gamla Chat-entrypoint ersätts av den kanoniska instruktionen och genererad entrypoint. Git-historiken bevarar de tidigare filerna.

Custom GPT var aktivt i 1.5; 1.7.1 har pensionerat automatisk Custom GPT-distribution. Manuell installation dokumenteras. Alla sex nya paket byggs; värdverktyg för bildgenerering är kritiskt. Claude Projects/Skills/Plugin och OpenCode har reducerad funktion utan ett sådant verktyg. Chat och OpenAI Plugin behöver också verifierad tillgång i aktuell värdmiljö. Inga bildresultat eller full funktion påstås på basis av ZIP-bygget.

## Lokal verifiering

Kanonisk lint: 0 fel, 0 varningar. Regression: 2 tester godkända (hashkontroll av samtliga originalresurser och runtimekontrakt). Projektets final hygiene och distributionsvalidering godkända. Leveransvalidator för aktuella mål och SHA-256 godkända. ZIP-strukturerna är skilda och Claude Plugin innehåller inga inbäddade arkiv. Byggmotor och fem originalscheman är hämtade från 1.7.1 (motor installerad från plugin; schemas från Git-tag v1.7.1, commit 249617f622e37d762c4b27e3ea38b6148fb2b1f7).

GitHub CI och praktisk bildgenerering i värdarna är ännu inte verifierade.
