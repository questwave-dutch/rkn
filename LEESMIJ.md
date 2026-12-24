# RK Light Shows · optionele lokale FPP-scriptplug-in

Deze koppeling is uitsluitend voor de eigenaar van een eigen FPP-installatie. Ze staat standaard uit. Ze voegt twee los te kiezen scripts toe en wijzigt geen afspeellijsten, instellingen of bereikbaarheid van de speler.

## Werking

Start verstuurt het aantal minuten, stop verstuurt nul. De website toont bij het gekoppelde account tijdelijk LIVE. De startmelding is geen controle van de werkelijke weergave. Bij een gemiste stop verdwijnt het label vanzelf. De plug-in leest geen FPP-API, opent geen luisterpoort, pollt geen server, volgt geen redirects en voert geen antwoorden uit. Aan de serverkant wordt uitsluitend de HTTP-status 204 teruggegeven. Zoals bij iedere netwerkverbinding verwerkt de ontvanger wel het bron-IP. De applicatie legt dit niet vast in een toegangslog.

## Handmatig installeren op je eigen speler

Gebruik dit eerst op een aparte testopstelling. Vereist een Linux-installatie met gebruiker en groep fpp, de map /home/fpp/media/scripts, Python 3, een geldige klok en een TLS-client met X25519MLKEM768 zoals OpenSSL 3.5. Er is geen externe Git-repository nodig. Deze lokale scriptplug-in is niet opgenomen in de officiële catalogus.

1. Open op de website je accountmenu en kies ‘Mijn FPP-status’. Maak met je actuele authenticatorcode één statuscode. Die verloopt na 90 dagen. De nieuwste vervangt alle eerdere codes bij dit account.
2. Pak de ZIP uit op je eigen speler. Controleer de bestanden. Voer in de uitgepakte map uit.

~~~bash
cd fpp-rklights
sudo bash scripts/fpp_install.sh
sudo -u fpp /usr/bin/python3 -I /opt/rklights-link/publish.py setup
~~~

3. Vul uitsluitend de HTTPS-hoofdnaam van jouw community in. Het adres moet vanuit deze speler bereikbaar zijn. Localhost op de speler verwijst naar de speler zelf. Gebruik bij een geldig publiek certificaat een leeg CA-pad. Geef de statuscode alleen op bij de afgeschermde lokale prompt. Kies de werkelijke tijdsduur, bijvoorbeeld 44 minuten.
4. De twee nieuwe scripts heten RKLightShows-start.sh en RKLightShows-stop.sh. Kies ze alleen zelf in FPP als je een start- en stopmelding wilt publiceren. Gebruik bij een productievoorstelling een asynchrone scriptactie die het afspelen niet vertraagt. Bij verbindingsproblemen wordt geen commando naar FPP gestuurd.

## Loskoppelen

Trek eerst via de website je statuscode in. Verwijder eigen verwijzingen in FPP. Voer in de plug-inmap ‘sudo bash scripts/fpp_uninstall.sh’ uit. Dit verwijdert de twee eigen scripts, de module en de lokale statuscode. Deel nooit de configuratie uit /var/lib/rklights-link.

De statusmodule is getest tegen de lokale test-API met tijdelijke gegevens. De installatie in FPP en bediening van een echte playlist zijn niet uitgevoerd. De naam van een scriptactie hangt van de FPP-versie af.

Referentie [FPP-ontwikkeldocumentatie](https://github.com/FalconChristmas/fpp/blob/master/docs/Plugin_Development.md).
