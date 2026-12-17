# Site de Florence Francillon

Site statique (HTML/CSS/JS), contenu dans `data/*.json`. Les modifications se font directement dans [Pages CMS](https://app.pagescms.org), avec un compte GitHub ayant accès au dépôt.

## Mise en ligne
Le site est publié par **GitHub Pages** depuis la branche `main`, à la racine du dépôt (`/`). Les changements envoyés sur `main` déclenchent automatiquement une mise à jour du site :

https://keysharpener.github.io/flo-site/

Pour vérifier ou configurer la publication : dépôt GitHub → **Settings → Pages → Build and deployment**, choisir **Deploy from a branch**, puis `main` et le dossier `/ (root)`.

## Domaine personnalisé : florencefrancillon.fr
1. Dans le dépôt, ouvrir **Settings → Pages**. Saisir `florencefrancillon.fr` dans **Custom domain**, puis enregistrer. GitHub ajoute le fichier `CNAME` au dépôt.
2. Chez le fournisseur DNS du domaine, ajouter ces enregistrements `A` pour l'hôte `@` (domaine racine) :

   ```text
   185.199.108.153
   185.199.109.153
   185.199.110.153
   185.199.111.153
   ```

   Pour IPv6, ajouter aussi les enregistrements `AAAA` pour `@` :

   ```text
   2606:50c0:8000::153
   2606:50c0:8001::153
   2606:50c0:8002::153
   2606:50c0:8003::153
   ```

   Supprimer les enregistrements `A` ou `AAAA` existants qui pointent ailleurs. Ne pas supprimer les enregistrements utilisés pour les e-mails.
3. Attendre la propagation DNS (jusqu'à 24 heures), puis retourner dans **Settings → Pages**. Quand le domaine est vérifié, activer **Enforce HTTPS**.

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
- `_redirects` : ancien fichier de redirections, non pris en charge par GitHub Pages.
- `GUIDE_FLORENCE.md` : mode d'emploi de Pages CMS.
