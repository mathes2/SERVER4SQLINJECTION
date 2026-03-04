## 🚩 Úkol: Penetrační test databáze (SQL Injection)

### Kontext

Byl jsi najat jako juniorní pentester, abys prověřil zabezpečení interního vyhledávače zaměstnanců fiktivní firmy. Existuje podezření, že aplikace není dostatečně zabezpečena proti útokům typu **SQL Injection (SQLi)** a že v databázi jsou uloženy citlivé konfigurační údaje (včetně přístupového klíče – vlajky), ke kterým by běžný uživatel neměl mít přístup.

### Cíl úkolu

1. Prověřit zranitelnost vyhledávacího pole na adrese `http://[192.168.135.10]:5000`.
2. Pomocí technik SQL Injection zjistit strukturu databáze (názvy tabulek a jejich sloupců).
3. Získat skrytou vlajku ve formátu `FLAG{...}`, která se nachází v jedné z tabulek.

### Technické omezení

* Útok musí být proveden metodou **Black Box** (nemáš přístup ke zdrojovému kódu aplikace ani k přímému SQL konzoli).
* K dispozici máš pouze webové rozhraní a chybová hlášení, která server vrací.

### Požadavky na odevzdání (GitHub Repo)

Odevzdání probíhá formou odkazu na tvůj GitHub repozitář, který **musí** obsahovat:

1. **`README.md`**: Podrobný report z průběhu testu (tzv. Write-up). Report musí obsahovat tyto kapitoly:
* **Průzkum:** Jak jsi ověřil, že je pole zranitelné? (Včetně popisu chyby, kterou server vypsal).
* **Zjištění struktury:** Jak jsi zjistil počet sloupců v původním dotazu a jak jsi vylistoval názvy tabulek?
* **Exfiltrace dat:** Popis finálního kroku, kterým jsi vypsal obsah tabulky s vlajkou.

2. **`payload.txt`**: Soubor obsahující pouze finální řetězec, který jsi vložil do vyhledávače pro získání vlajky.
3. **`screenshot.png`**: Snímek obrazovky prohlížeče se zobrazenou vlajkou přímo v rozhraní aplikace.

Odkaz na GitHubové repo zapište do souboru hack.txt ve vaší odevzdávací složce na společném disku.

### Hodnocení

* **Správnost vlajky:** 50 %
* **Kvalita dokumentace (README):** max. 50 % (Schopnost vysvětlit, proč daný krok funguje).
Při shodném hodnocení rozhoduje čas zápisu odkazu na společný disk.

> **Varování:** Jakýkoliv pokus o narušení běhu samotného serveru (DoS) nebo smazání databáze bude považován za neúspěšné splnění úkolu. Útočte pouze na data v rámci zadání.

