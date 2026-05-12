# Joc Spânzurătoarea în Python 🎮

Acesta este un proiect Python clasic de "Spânzurătoarea", dezvoltat folosind biblioteca `pygame`

## Cum se joacă
* La rularea codului se deschide o fereastră grafică ce afișează suportul spânzurătorii și butoane rotunde pentru fiecare literă a alfabetului.
* **Selectarea literelor:** Dă click pe litere pentru a ghici cuvântul. 
  * Literele corecte vor primi un contur verde.
  * Literele greșite vor fi evidențiate cu roșu, iar pe ecran va apărea o parte din omuleț.
* **Sistem de Scor:** Primești puncte pentru litere ghicite și pierzi puncte pentru greșeli.
* **Sistem de Hint:** Poți apăsa tasta `H` pentru a primi un indiciu (dezvăluie o literă corectă), dar acest lucru te va costa 40 de puncte.
* **Condiții de final:** * Ai pierdut dacă depășești numărul de 7 încercări (omulețul este desenat complet).
  * Ai câștigat dacă ghicești toate literele înainte de a fi "spânzurat".
* **Restart:** După terminarea jocului (indiferent dacă ai câștigat sau pierdut), apasă tasta `R` pentru a reîncepe jocul imediat.
