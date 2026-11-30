# VB_Scripts
VB Scripts werden in ArcGis Pro Projekten nicht mehr unterstützt. Repository wird gebraucht um durch die Ordner zu gehen und alle layers zu finden in Projekten welche VB Scripts verwenden.

 Code im moment:
 ### Main Code Block:
Geht durch die Ordner und Unterordner im definierten "MainFolder" mit einer rekursiven Funktion von pathlib um alle .aprx files zu finden. Danach wird über diese liste gelooped und die .aprx Dateien werden unzipped und je nach Version werden die XML oder die JSON gelesen um nach VBScripts zu suchen.

Schreibt nur eine Zusammenfassung der Resultate in ein FileSummary.txt file
Output wurde für AFS_Dynamic_mapUrgeschichteRelaunch.aprx manuell überprüft und die Resultate stimmen überrein.(Alle Layer die Beschriftungen mit VBScript haben sind gelistet) Es wurden keine weggelassen und keine extra hinzugefügt.

Test for readme branch changes
