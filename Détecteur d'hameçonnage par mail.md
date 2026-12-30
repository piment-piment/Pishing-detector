Détecteur d'hameçonnage par mail en python:



\- Objectif définir un taux de risque en fonction des différents élément repéré;

* faible
* suspect/risqué
* élevé



Une attaque par hameçonnage comporte un ou plusieurs des éléments suivants:



Faute d'orthographe, sensation d'urgence, mail inattendu, pièce jointe inattendu, url différent, demande des informations confidentiel/ personnel.



new outils:

* open(file, mode) -r pour lire et penser à .close pour fermer le fichier ou utilise with devant open
* file.read() 
* objectif lire un mail en txt puis l'analyser sur les critères est afficher les problèmes détectés, et un score de risque en ajoutant 1 a chaque prob

