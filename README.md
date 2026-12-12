# Prijava kvarova – školski kabineti

Specifikacija i UML model sistema za prijavu kvarova računara u školskim kabinetima.
Projektni zadatak iz predmeta Razvoj softverskih projekata (RSP), Tema 2, Tehnička škola Mladenovac.

**Aplikacija nije implementirana.** Repozitorijum sadrži samo dokumentaciju i UML model:
specifikaciju zahteva, scenarije, ADR, dijagrame i skice ekrana.

## Tim (grupa B)

- Miloš Lazić
- Stefan Juruković

## Struktura

```
docs/                specifikacija (.docx i .pdf po verzijama), zahtevi i scenariji u Markdown-u,
                     skice ekrana
models/              izvorne datoteke UML dijagrama (.drawio)
models/exports/      čitljivi izvozi dijagrama (.png)
CHANGELOG.md         promene između predatih verzija
```

## Potrebni alati

- **draw.io / diagrams.net** za UML dijagrame (besplatan, radi u pregledaču)
- **Microsoft Word** ili LibreOffice Writer za specifikaciju (.docx); PDF se otvara u bilo kom pregledaču PDF-a

## Kako otvoriti model i dokumentaciju

- **Dijagrami:** na [app.diagrams.net](https://app.diagrams.net) izabrati File → Open from → Device,
  pa otvoriti fajl iz `models/`. Fajlovi u `models/exports/` su samo slike za čitanje.
- **Specifikacija:** `docs/` sadrži .docx (izvorni dokument) i .pdf (predata verzija).
- **Zahtevi i scenariji** su i u Markdown fajlovima u `docs/`, da se izmene vide u Git istoriji.

Napomena: draw.io crta dijagrame kao slike i nema zajednički model. Doslednost naziva klasa,
uloga, statusa i operacija između dijagrama i specifikacije proverena je ručno.

## Verzije

| Verzija | Predato | Tag | Sadržaj |
|---|---|---|---|
| 0.1 | 18.11.2026. | `docs-v0.1` | specifikacija: 10 poglavlja, FR i NFR |
| 0.2 | 12.12.2026. | `docs-v0.2` | UML dijagrami, ADR-001, scenariji, ispravljena specifikacija |

Detalji izmena su u [CHANGELOG.md](CHANGELOG.md).

## Kako radimo

- Svaka izmena ide kroz posebnu granu i pull request na `main`; drugi član pregleda izmenu pre spajanja.
- Imena grana: `docs/<opis>`, `models/<opis>`, `chore/<opis>`.
- Commit poruke po Conventional Commits: `docs: dodaj scenario SC-01`, `chore: dodaj .gitignore`.
- Za binarne fajlove (.docx, .drawio) u jednom trenutku radi samo jedan urednik.
- Uz svaku predatu verziju ažurira se CHANGELOG i postavlja tag `docs-vX.Y`.

## Korišćenje veštačke inteligencije

Način korišćenja AI alata opisan je u odeljku „Napomena o korišćenju veštačke inteligencije”
na kraju specifikacije.
