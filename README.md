<p align="center">
  <img src="custom_components/mroom/brand/icon@2x.png" alt="M Room" width="128">
</p>

<h1 align="center">M Room</h1>

<p align="center">
💈 Home Assistant -integraatio: M Room -parturien jonotilanne kotiin. Odotusaika, jono, parturit, aukioloajat ja lyhin jono valitsemistasi liikkeistä.<br>
<em>M Room barbershop queue status for Home Assistant: wait time, queue, barbers, opening hours and the shortest queue among the shops you choose.</em>
</p>

<p align="center">
  <a href="https://github.com/PilcQ/ha-mroom/actions/workflows/validate.yml"><img src="https://img.shields.io/github/actions/workflow/status/PilcQ/ha-mroom/validate.yml?branch=main&label=Validate&logo=github" alt="Validate"></a>
  <a href="https://github.com/PilcQ/ha-mroom/actions/workflows/tests.yml"><img src="https://img.shields.io/github/actions/workflow/status/PilcQ/ha-mroom/tests.yml?branch=main&label=Tests&logo=pytest" alt="Tests"></a>
  <a href="https://my.home-assistant.io/redirect/marketplace_repository/?owner=PilcQ&repository=ha-mroom&category=integration"><img src="https://img.shields.io/badge/Marketplace-Default-41BDF5.svg?logo=home-assistant" alt="Marketplace"></a>
  <a href="https://github.com/PilcQ/ha-mroom/releases"><img src="https://img.shields.io/github/v/release/PilcQ/ha-mroom?include_prereleases&label=release" alt="Release"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/PilcQ/ha-mroom" alt="License"></a>
  <a href="https://www.home-assistant.io/"><img src="https://img.shields.io/badge/Home%20Assistant-2025.2%2B-41BDF5?logo=home-assistant" alt="Home Assistant"></a>
  <a href="https://analytics.home-assistant.io/custom_integrations.json"><img src="https://img.shields.io/badge/dynamic/json?color=41BDF5&logo=home-assistant&label=installations&cacheSeconds=15600&url=https://analytics.home-assistant.io/custom_integrations.json&query=$.mroom.total" alt="Installations"></a>
  <a href="https://github.com/PilcQ/ha-mroom/commits/main"><img src="https://img.shields.io/github/last-commit/PilcQ/ha-mroom" alt="Last commit"></a>
  <a href="https://github.com/PilcQ/ha-mroom/issues"><img src="https://img.shields.io/github/issues/PilcQ/ha-mroom" alt="Issues"></a>
  <a href="https://github.com/PilcQ/ha-mroom/stargazers"><img src="https://img.shields.io/github/stars/PilcQ/ha-mroom?style=flat" alt="Stars"></a>
  <a href="https://www.buymeacoffee.com/pilcq"><img src="https://img.shields.io/badge/Buy%20me%20a%20coffee-pilcq-FFDD00?logo=buymeacoffee&logoColor=black" alt="Buy Me a Coffee"></a>
</p>

> Epävirallinen integraatio. Ei M Roomin tekemä eikä tukema.

> [!TIP]
> **Sama näkymä puhelimeen ilman Home Assistantia:** [pilcq.github.io/mroom-app/](https://pilcq.github.io/mroom-app/)
>
> Ilmainen, ei vaadi sovelluskauppaa eikä kirjautumista. Valitse ensin oma M Room -liikkeesi, niin aloitusnäytön kuvake avaa aina sen. Näin saat sen aloitusnäytölle:
>
> - **iPhone ja iPad:** avaa osoite Safarissa, valitse **Jaa** (neliö ja nuoli ylös; uudemmissa
>   iOS-versioissa valikon **⋯** takana) → **Lisää Koti-valikkoon** → **Lisää**.
> - **Android:** avaa osoite Chromessa ja valitse **Asenna**, jos sivu ehdottaa sitä. Muuten valikko **⋮** →
>   **Lisää aloitusnäytölle** → **Asenna**.
>
> Lisätietoja: [mroom-app](https://github.com/PilcQ/mroom-app)

> 🌐 **Esittely kuvien kanssa:** [mitä integraatio tekee ja miten saat sen käyttöön](https://www.kulppalabs.fi/home-assistant/mroom/) (Kulppa Labs)

## Mitä integraatio tekee

M Room on ajanvaraukseton parturiketju, jonka jonotilanteen voi katsoa [My M Room](https://my.mroom.com/) -palvelusta kirjautumatta. Integraatio hakee kaikkien liikkeiden tilanteen yhdellä pyynnöllä ja näyttää valitsemasi liikkeet Home Assistantissa:

- arvioitu odotusaika minuutteina
- jonossa ja palveltavana olevat asiakkaat
- partureita töissä
- jonon tila: avoin, täynnä tai suljettu
- auki ja sulkeutuu pian
- aukeaa ja sulkeutuu tänään, ja milloin suljettu liike aukeaa seuraavaksi
- **etäisyys liikkeeseen** kotoa tai valitsemasi henkilön sijainnista
- **Lyhin jono**: valitsemistasi liikkeistä se, jossa odotus on nyt lyhin
- **Kävin M Roomissa** -painike ja **Edellinen käynti** -päivämäärä parturimuistutuksia varten
- valmis dashboard-kortti, joka tulee integraation mukana

Tiedot päivittyvät minuutin välein, kun jokin valituista liikkeistä on auki tai aukeamassa, ja muulloin vartin välein.

## Asennus

### Marketplace (suositeltu)

[![Avaa Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=PilcQ&repository=ha-mroom&category=integration)

1. Mene **Asetukset → Marketplace** ja hae nimellä **M Room**, tai avaa integraatio suoraan yllä olevasta napista.
2. Asenna **M Room** ja käynnistä Home Assistant uudelleen.

**Jos haku ei löydä integraatiota**, lisää se omana repona: **Asetukset → Marketplace → ⋮ → Omat repositoriot** (*Custom repositories*), osoite `https://github.com/PilcQ/ha-mroom` ja tyyppi Integraatio. Asenna se sitten samalla tavalla.

### Käsin

1. Lataa `mroom.zip` [uusimmasta julkaisusta](https://github.com/PilcQ/ha-mroom/releases/latest).
2. Pura se kansioon `config/custom_components/mroom/`.
3. Käynnistä Home Assistant uudelleen.

## Käyttöönotto

[![Lisää integraatio](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=mroom)

**Asetukset → Laitteet ja palvelut → Lisää integraatio → M Room**, ja valitse yksi tai useampi liike. Tunnuksia ei tarvita.

Liikkeitä voi vaihtaa myöhemmin kohdasta **Määritä uudelleen**. Säilytettävien liikkeiden entiteetit pysyvät ennallaan.

### Etäisyys: kotoa vai henkilön sijainnista

Etäisyys mitataan oletuksena kotoa (Home Assistantin kotialue). Kohdasta **Asetukset → Laitteet ja palvelut → M Room → ⚙️ Asetukset** voit valita henkilön tai laitteen seurannan (esim. puhelimen), jolloin etäisyys lasketaan sen sijainnista ja päivittyy, kun liikut.

- Kun henkilön sijainti on tiedossa, etäisyys lasketaan siitä. Jos henkilö on jollain alueella (esim. Työ), käytetään alueen sijaintia.
- Kun sijaintia ei saada (puhelin ei raportoi, tila tuntematon tai ei saatavilla), käytetään automaattisesti kotia. Kun sijainti palaa, etäisyys lasketaan taas henkilöstä.
- Etäisyys-anturin attribuutti **Mitattu kohteesta** (`measured_from`) kertoo, kumpaa käytettiin.
- Etäisyys on linnuntietä, ei ajomatka. Yksikkö seuraa Home Assistantin yksikköjärjestelmää (km tai mailit).

## Entiteetit

Jokainen liike on oma laitteensa, esimerkiksi *M Room Riihimäki, Keskuskatu*:

| Entiteetti | Esimerkki | Huomio |
|---|---|---|
| Odotusaika | 15 min | Tyhjä, kun jono on täynnä tai suljettu, ja aina kun liike on kiinni (jono voi näyttää avointa jo ennen avaamista, mutta siihen ei voi vielä liittyä). Attribuuteissa parturi ja jonoon liittymisen linkki. |
| Jonossa | 2 asiakasta | |
| Palveltavana | 3 asiakasta | |
| Partureita töissä | 3 parturia | |
| Jono | Avoin / Täynnä / Suljettu | Täynnä tarkoittaa, ettei jonoon oteta enää uusia. Näin käy yleensä 20–60 min ennen sulkemista. |
| Auki | päällä / pois | |
| Sulkeutuu pian | päällä / pois | Päällä viimeiset 30 min ennen sulkemista. |
| Aukeaa tänään, Sulkeutuu tänään | 10.00, 18.00 | Tyhjä, jos liike on tänään kiinni. |
| Aukeaa seuraavaksi | ma 10.00 | Oletuksena pois käytöstä. Sama tieto on myös Odotusajan attribuuttina. |
| Etäisyys | 12,9 km | Linnuntietä kotoa tai valitusta henkilöstä, ks. yllä. |

Yhteisessä *M Room* -laitteessa:

| Entiteetti | Kuvaus |
|---|---|
| Lyhin jono | Liike, jossa odotus on nyt lyhin. Mukana vain auki olevat liikkeet, joiden jono on avoin. |
| Lyhin odotus | Lyhimmän jonon odotusaika minuutteina. |
| Kävin M Roomissa | Painike, joka asettaa Edellisen käynnin tälle päivälle. |
| Edellinen käynti | Päivämäärä, jonka voi myös asettaa käsin. Säilyy uudelleenkäynnistyksen yli. |

## Dashboard-kortti

<img src="docs/images/mroom-card.png" alt="M Room -kortti: liikkeet allekkain, odotusajat vihreänä, keltaisena, punaisena ja harmaana" width="380" align="right">

**M Room Card** tulee integraation mukana: kun integraatio on asennettu, kortti löytyy kojelaudan **Lisää kortti** -valikosta hakusanalla *M Room*. Erillistä asennusta tai resurssin lisäämistä ei tarvita. Kortti näyttää liikkeet allekkain, ja odotusaika näkyy isolla ja värikoodattuna: vihreä, keltainen, punainen tai harmaa, kun jono on täynnä tai liike on kiinni. Lähin liike on ylimpänä, ja nimen perässä näkyy etäisyys (järjestyksen voi vaihtaa kortin asetuksista: lyhin odotus ensin tai oma järjestys), ja suljetun liikkeen kohdalla lukee, milloin se aukeaa (esim. *Aukeaa ma 10.00*). Kiinni olevan liikkeen odotusaikaa ei näytetä: sen paikalla on kuu ja teksti *Kiinni*, tai aurinko ja lähtölaskenta (*Aukeaa 25 min päästä*), kun liike aukeaa tunnin sisällä. Lyhin jono on merkitty, ja sen kohdalla näkyy parturi, jolla on lyhin jono (esim. *Lyhin jono: Make*), ja Liity jonoon -linkki avaa My M Roomin; molemmat vain auki olevilla liikkeillä. Kortin tekstit näkyvät Home Assistant -profiilisi kielellä (suomi tai englanti), ja ajat ja luvut valitsemassasi muodossa. Asetukset ja lähdekoodi löytyvät [ha-mroom-card](https://github.com/PilcQ/ha-mroom-card)-reposta.

```yaml
type: custom:mroom-card
```

Jos kortti ei näy heti integraation asentamisen tai päivittämisen jälkeen, päivitä selain (Ctrl+F5) tai tyhjennä sovelluksen välimuisti.

Ilman korttia toimii myös tavallinen entiteettikortti:

```yaml
type: entities
title: M Room
entities:
  - entity: sensor.m_room_shortest_queue
  - entity: sensor.m_room_shortest_wait
  - entity: button.m_room_i_visited_m_room
  - entity: date.m_room_last_visit
```

<br clear="right">

## Valmiit automaatiot (blueprintit)

Tuo pohja napista, valitse **Luo automaatio** ja täytä kentät. Ilmoitus lähetetään puhelimeen, jossa on Home Assistant -sovellus.

| Blueprint | Mitä se tekee | Asetukset | Tuo |
|---|---|---|---|
| **Nyt ei ole jonoa** ([tiedosto](blueprints/automation/mroom/no_queue.yaml)) | Ilmoittaa, kun odotus putoaa rajan alle ja olet lähellä, tai kun lähdet töistä ja jono on jo lyhyt. Ilmoitusta napauttamalla pääset liittymään jonoon. | Odotusaika (Lyhin odotus tai yksittäinen liike), raja (oletus 10 min), henkilö, lähellä-alueet (esim. Koti), työpaikan alue, hiljainen aika, laite | [![Tuo blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2FPilcQ%2Fha-mroom%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fmroom%2Fno_queue.yaml) |
| **Parturin aika** ([tiedosto](blueprints/automation/mroom/haircut_reminder.yaml)) | Muistuttaa, kun edellisestä käynnistä on kulunut valittu aika (oletus 5 viikkoa) ja jono on lyhyt. Ilmoituksen **Kävin M Roomissa** -napilla kuittaat käynnin. | Edellinen käynti, Kävin M Roomissa -painike, viikot, odotusaika, raja (oletus 20 min), kellonajat, laite | [![Tuo blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2FPilcQ%2Fha-mroom%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fmroom%2Fhaircut_reminder.yaml) |

Molemmat pysyvät hiljaa, kun arvo palaa uudelleenkäynnistyksen jälkeen tai on tuntematon. Parturin aika muistuttaa enintään kerran päivässä.

Käyttöönotto: avaa nappi, valitse **Tuo blueprint**, sitten **Asetukset → Automaatiot → Blueprintit → Luo automaatio**, ja täytä kentät. Jos haluat ilmoituksen muualle kuin puhelimeen, muokkaa alla olevaa esimerkkiä.

## Esimerkkiautomaatio

Ilmoitus, kun lyhin odotus putoaa alle 10 minuuttiin:

```yaml
triggers:
  - trigger: numeric_state
    entity_id: sensor.m_room_shortest_wait
    below: 10
conditions:
  - condition: template
    value_template: "{{ trigger.from_state.state not in ['unknown', 'unavailable'] }}"
actions:
  - action: notify.notify
    data:
      title: Nyt ei ole jonoa
      message: >-
        {{ states('sensor.m_room_shortest_queue') }}: odotus
        {{ states('sensor.m_room_shortest_wait') }} min
```

## Tietolähde ja lisenssi

Tiedot tulevat samasta julkisesta rajapinnasta, jota [my.mroom.com](https://my.mroom.com/) käyttää jonotilanteen näyttämiseen ilman kirjautumista. Integraatio hakee kaikki liikkeet yhdellä pyynnöllä enintään kerran minuutissa. Tiedot kuuluvat M Roomille. Integraatio ei ole M Roomin tekemä eikä tukema.

## Vianetsintä

- **Odotusaika on tyhjä**: jono on täynnä tai liike on kiinni. Katso *Jono*-entiteetti.
- **Entiteetit ovat poissa käytöstä**: rajapinta ei vastaa. Integraatio yrittää uudelleen automaattisesti.
- Lisää lokitusta: `logger: logs: custom_components.mroom: debug`
- Diagnostiikkatiedot eivät sisällä valitsemiasi liikkeitä eivätkä sijainteja.

## Poistaminen

**Asetukset → Laitteet ja palvelut → M Room → ⋮ → Poista**, ja sen jälkeen poista integraatio Marketplacesta.

## In English

Unofficial integration for M Room barbershops in Finland. Choose one or more shops in the setup. Each shop gets wait time, queue, barbers working, queue state, open, closing soon and today's opening hours. A shared device adds the shortest queue among your shops, an "I visited M Room" button and a "Last visit" date. No account is needed: the data comes from the public endpoint that my.mroom.com uses.

Each shop also has a **Distance** sensor (straight line, in your unit system). By default it is measured from home. In the integration's options you can choose a person or device tracker instead: the distance then follows that location as it moves, and falls back to home whenever the location is not known. The `measured_from` attribute shows which one was used.

**Phone app:** the same queue view without Home Assistant is at [pilcq.github.io/mroom-app/](https://pilcq.github.io/mroom-app/). Pick your shop, then add it to the home screen: on iPhone/iPad open it in Safari, tap **Share** → **Add to Home Screen**; on Android open it in Chrome and tap **Install** (or menu **⋮** → **Add to Home screen**).

While a shop is closed, its wait time is empty and it is left out of the shortest queue, even if the queue already reads open before the doors open: nobody can join it yet, so the figure is only a guess. The card shows a moon instead, or a sunrise with a countdown when the shop opens within the hour.

## Kehitys

```bash
pip install -r requirements_test.txt
pytest
```

Testit käyttävät tallennettuja vastauksia, eivätkä ne tee verkkokutsuja.

## Tuki

Lisää integraatioita ja puhelinsovelluksia: [Kulppa Labs](https://www.kulppalabs.fi/home-assistant/).

Jos löydät virheen tai sinulla on idea, avaa [issue](https://github.com/PilcQ/ha-mroom/issues). Jos integraatio on sinulle hyödyllinen, voit tarjota kahvit:

<a href="https://www.buymeacoffee.com/pilcq"><img src="https://img.shields.io/badge/Buy%20me%20a%20coffee-pilcq-FFDD00?style=for-the-badge&logo=buymeacoffee&logoColor=black" alt="Buy Me a Coffee"></a>

## Lisenssi

Koodi: [MIT](LICENSE). Jonotiedot kuuluvat M Roomille.
