liste_urgence = ['urgence', 'urgent', 'problèmes', 'problème', 'alerte de sécurité', 'compte suspendu', 'demande de confirmation',\
    'menace', '24 heures', 'dernière chance', 'dernier délai', 'délai dépassé', 'compte compromis', 'confirmez votre identité',\
    'mettez à jour vos informations', 'vérification obligatoire', 'procédure confidentielle', 'conformément à la réglementation',\
        'paiement refusé', ' impayé', 'prélèvement rejeté', 'activité suspecte', 'connexion inhabituelle']

info_perso = ['mot de passe', 'code pin', 'carte bancaire', 'rib', 'numéro de sécurité social', 'identifiant']

piece_jointe = ['.exe', '.zip', '.rar', '.scr', '.js', '.bat', '.docm', '.pdf', '.msi', '.com', '.pif', '.cpl', '.vbs'\
                '.vbe']

l_rassurante = ['cher client', 'veillez cliquer ici', "salut, c'est le support", "pas d'inquiétude", 'ne tarde pas'\
                'fais-le maintenant', 'on va régler ça rapidement', "c'est assez urgent", "bonjour, c'est ton conseiller"\
                "valide la notification", "tu risques de perdre l'accès", "après, ce sera trop tard"]

def mail_suspect(fichier):
    with open(fichier, encoding='utf-8', errors='replace') as f:
        return f.read()

def verification():
    print("Bonjour, je vais analyser votre mail, et évaluer le risque d'hameçonnage"'\n'"Entrer le nom votre mail:")
    mail = input()
    test_urgence = False
    test_info_perso = False
    test_piece_jointe = False
    test_l_rassurante = False
    niveau_risque = 0
    compteur_urgence = 0
    compteur_info_perso = 0
    compteur_piece_jointe = 0
    compteur_l_rassurante = 0
    mail_lower = mail_suspect(mail).lower()
    for i in liste_urgence:
        if i in mail_lower:
            compteur_urgence += 1
            test_urgence = True
    if test_urgence == True:
        niveau_risque += 1
    for i in info_perso:
            if i in mail_lower:
                compteur_info_perso += 1
                test_info_perso = True
    if test_info_perso == True:
        niveau_risque += 1
    for i in piece_jointe:
            if i in mail_lower:
                compteur_piece_jointe += 1
                test_piece_jointe = True
    if test_piece_jointe == True:
        niveau_risque += 1
    for i in l_rassurante:
            if i in mail_lower:
                compteur_l_rassurante += 1
                test_l_rassurante = True
    if test_l_rassurante == True:
        niveau_risque += 1
    if niveau_risque == 0:
        print("Votre mail est n'as activé aucune alerte, restez tout de même vigilant.")
    if niveau_risque == 1:
        print("Niveau 1: Le mail a détecté quelque chose, prenez connaissance du problème.")
    if niveau_risque == 2:
        print("niveau 2: Ce mail est risqué, observez ce qui à été détecté, et prenez le temps d'analyser avant d'agir.")
    if niveau_risque == 3:
        print("niveau 3: Ce mail est dangeureux, ne faites rien, signalez-le.")
    if niveau_risque == 4:
        print("niveau 4: Ne faites absolument rien, ne cliquez sur aucun lien et signalez-le.\n\
             Vous pouvez également prendre contacte auprès du service mentionné en passant par le site officiel ou information fiable dont vous disposez.")
    if test_urgence == True:
         print(f"- Avec {compteur_urgence}, terme(s) destiné à sucité de la peur.\nEt donc de vous faire, faire un action dans la précipitation.\nN'agissez jamais dans ce cas, est renseignez vous directement auprés du service mentionné.")
    if test_info_perso == True:
        print("- Ce mail vous demande sûrement des informations personnelles, attention.") 
    if test_piece_jointe == True:
        print(f"- Il y à une pièce jointe, voire plusieurs, ne cliquer jamais sur une pièce jointe suspecte.\nIly à {compteur_info_perso} fichier.")
    if test_l_rassurante == True:
         print("- Ce mail est dangeureux car l'expéditeur utilise des formules rassurantes pour vous mettre en confiance.")
    return

verification()