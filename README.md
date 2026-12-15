# Site de Florence Francillon

Site statique (HTML/CSS/JS), contenu dans `data/*.json`. Les modifications se font directement dans [Pages CMS](https://app.pagescms.org), avec un compte GitHub ayant accès au dépôt.

## Mise en ligne
1. Créer un dépôt GitHub, y pousser ce dossier.
2. Netlify → Add new site → Import from Git (pas de build, dossier de publication `/`).
3. Domaine : ajouter florencefrancillon.fr dans Netlify → Domain management.

## Modifier le contenu
Ouvrir [Pages CMS](https://app.pagescms.org), se connecter avec un compte GitHub personnel autorisé sur `keysharpener/flo-site`, puis modifier les contenus du dépôt. Les changements enregistrés dans Pages CMS sont envoyés à GitHub et déclenchent le déploiement du site.

## Images
Les images du site sont stockées dans `images/uploads/` et référencées dans `data/*.json`. Après chaque push sur `main` qui modifie ces dossiers, le workflow GitHub Actions `cms-media-maintenance` :
- supprime les images sans référence après 48 heures (au prochain lancement du workflow) ;
- convertit les images JPG/JPEG/PNG référencées en WebP (1800 px maximum, qualité 82) et met à jour les chemins dans les fichiers JSON ;
- enregistre automatiquement les changements dans le dépôt.

Les originaux JPG/JPEG/PNG sont supprimés après conversion. L'optimisation est automatique ; aucun script local n'est nécessaire.

## Aperçu local
Ne pas ouvrir index.html par double-clic (le navigateur bloque la lecture des fichiers JSON).
Dans ce dossier : `python3 -m http.server 8000`, puis http://localhost:8000

## Autres fichiers utiles
- `_redirects` : anciennes URLs → nouvelle page (Netlify).
- `GUIDE_FLORENCE.md` : mode d'emploi de Pages CMS.
