# Site de Florence Francillon

Site statique (HTML/CSS/JS), contenu dans `data/*.json`, édité via Decap CMS sur `/admin`.

## Mise en ligne
1. Créer un dépôt GitHub, y pousser ce dossier.
2. Netlify → Add new site → Import from Git (pas de build, dossier de publication `/`).
3. Dans `admin/config.yml`, vérifier la ligne `repo:` (keysharpener/flo-site).
4. Authentification du CMS : créer une GitHub OAuth App (callback `https://api.netlify.com/auth/done`), puis Netlify → Site configuration → Access & security → OAuth → Install provider GitHub. Donner à Florence un accès en écriture au dépôt.
5. Domaine : ajouter florencefrancillon.fr dans Netlify → Domain management.

## Images
Les photos pointent pour l'instant vers l'ancien site. Les télécharger dans `images/uploads/` et corriger les chemins (ou les remplacer via /admin) avant de couper l'ancien site.

## Aperçu local
Ne pas ouvrir index.html par double-clic (le navigateur bloque la lecture des fichiers JSON).
Dans ce dossier : `python3 -m http.server 8000`, puis http://localhost:8000

## Images, redirections
- `python3 fetch_images.py` : rapatrie les images de l'ancien site.
- `python3 optimize_images.py` : convertit en WebP 1600 px (originaux dans `originals/`, non publié).
- `_redirects` : anciennes URLs → nouvelle page (Netlify).
- `GUIDE_FLORENCE.md` : mode d'emploi du CMS pour Florence (remplacer le prénom si besoin).

## Mise à jour : sections séparées
Après avoir remplacé les fichiers du site, lancer **une fois** `python3 migrate_data.py` (sépare data/site.json en bio.json, sculptures.json, expositions.json et crée sections.json).
