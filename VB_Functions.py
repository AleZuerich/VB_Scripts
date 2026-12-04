import zipfile as zip
import xml.etree.ElementTree as ET
import json
import traceback
from pathlib import Path

#Python Functions for VB scripts
def filereader(aprxFile,files_with_VBScript):

    aprxPath = Path(aprxFile) #Definiert das path element für das aprx file

    list_of_xmlfiles_withVBS = [] #Setzt liste an xml files zurück die in das Dictionary geschrieben werden 
    #(Die files für die layers sind immer .xml auch wenn sie in neueren Versionen im json Format geschrieben werden)

    with zip.ZipFile(aprxPath, "r") as unzipped_aprx: #ZipFile kann auch .aprx "unzippen" und die Ordnerstruktur öffnen muss also nicht umbenannt werden
            with unzipped_aprx.open('DocumentInfo.xml') as documentInfo: #DocumentInfo.XML lesen um die Versionsnummer zu finden   
                docuinfo = ET.parse(documentInfo)
                rootdocuinfo = docuinfo.getroot()
                versionnumber = rootdocuinfo.find('Version') #Versionsnummer definieren (Ab mind. 3.0 sind die Layer files JSON vorher XML)

                try: #Try block falls keine Versionsnummer gefunden wird
                    if versionnumber is not None:
                        if int(versionnumber.text[0]) <3: #Vergleich der Versionsnummer alles vor 3.0 verwendet XML's
                        
                            #XML SECTION ACHTUNG variabeln in den XML sind eigentlich immer Gross geschrieben (Also die Attribute)
                            for filename in unzipped_aprx.namelist():
                                if filename.startswith('layers/'): #Schaut nur die XML's im Ordner Layer an
                                    try:
                                        with unzipped_aprx.open(filename) as opened_file: # Öffnet das erste file im Layer ordner
                                            parsed_xml = ET.parse(opened_file)  #Diese beiden Lines werden benötigt um das XML zu lesen (file_xml ist eine Klasse)
                                            file_xml = parsed_xml.getroot()
                                            ExpressionEngine_XML = file_xml.findall('LabelClasses/CIMLabelClass/ExpressionEngine') #Findet alle ExpressionEngine Attribute und schreibt sie in eine Liste
                                            if ExpressionEngine_XML: # Checkt das die Liste nicht leer ist
                                                for expression in ExpressionEngine_XML: #geht durch die liste
                                                    if expression.text == 'VBScript': #Checkt für VBScripts
                                                        visibility_value = file_xml.find('LabelVisibility')
                                                        if visibility_value.text is not None and visibility_value.text.lower() == 'true': #Test of LabelVisibility True ist aber xml speichert die werde als Text deshalb kann man nicht geegn den Boolean True testen
                                                            list_of_xmlfiles_withVBS.append(file_xml.find('Name').text)   #Hängt das XML an die Liste
                                                            files_with_VBScript[aprxFile.name] = list_of_xmlfiles_withVBS #Die Liste wird im Dictionary notiert.
                                                        else: pass
                                                    else: pass
                                            else: pass
                                    except Exception: 
                                        traceback.print_exc()
                                    
                        else: #Version ist mindestens 3.0 Heisst layers sind JSON files (aber immernoch .xml)
        
                            #JSON SECTION Achtung die Attribute heissen jenachdem anders zb LabelVisibility in XML aber labelVisibility in JSON
                            for filename in unzipped_aprx.namelist(): # geht durch die files im zip ordner
                                if filename.startswith('layers/'):  #Checkt ob das file im layer ordner liegt   
                                    try:
                                        with unzipped_aprx.open(filename) as opened_file:   #Öffnet das aktuelle file im zip file
                                            data = opened_file.read()
                                            file_json = json.loads(data.decode())   #liest die Daten mit json
                                            
                                            if file_json.get('labelClasses'):  # Prüft, ob der Schlüssel "labelClasses" im JSON-/Dictionary-Objekt vorhanden ist.
                                                value_labelClasses = file_json.get('labelClasses') #Extrahiert den Wert, welcher eine Liste ist.
                                                
                                                for i in range(0,len(value_labelClasses)): # Iteriert durch die Einträge in der Liste; normalerweise existiert nur eine Beschriftungsklasse.
                                                    
                                                    if value_labelClasses[i].get('expressionEngine') == 'VBScript':  # Prüft, ob der Wert von "expressionEngine" auf VBScript gesetzt ist.
                                                        visibility_value = file_json.get('labelVisibility')  # Dieser Schlüssel dient als globaler Ein-/Ausschalter für Beschriftungen. Falls sein Wert False ist, wird der Schlüssel normalerweise einfach weggelassen.
                                                        
                                                        if visibility_value == True:  # Falls VBScript gefunden wurde, wird geprüft, ob die Sichtbarkeit der Beschriftung auf True gesetzt ist
                                                            list_of_xmlfiles_withVBS.append(file_json["name"])   # (da der Schlüssel zwar normalerweise bei False weggelassen wird, aber dennoch explizit auf False gesetzt sein könnte).
                                                            files_with_VBScript[aprxFile.name] = list_of_xmlfiles_withVBS #Schreibt die layers in das Dictionary
                                                        else: pass
                                                    else: pass
                                            else: pass
                                    except Exception:
                                        traceback.print_exc()
                except: print("Es wurde kein DocumentInfo File gefunden um die Versionsnummer zu bestimmen")

    return files_with_VBScript 