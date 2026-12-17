# Guide : modifier mon site

Toutes les modifications se font directement sur [app.pagescms.org](https://app.pagescms.org), avec un compte GitHub personnel qui a accès au dépôt du site. Il n'est pas nécessaire de modifier les fichiers à la main.
Chaque modification est automatiquement repérée par rubrique (Biographie, Œuvres, Expositions…). Vous n'avez rien de plus à faire.

## Se connecter
1. Aller sur [app.pagescms.org](https://app.pagescms.org).
2. Se connecter avec son compte personnel GitHub.
3. Ouvrir le dépôt `keysharpener/flo-site`. Les contenus à modifier sont organisés en collections : Biographie, Œuvres, Sculptures, Sections libres et Expositions.

## Ajouter une œuvre
1. Ouvrir la collection **Œuvres** et créer une nouvelle entrée.
2. Seuls le **nom** et au moins **une photo** sont obligatoires. Le reste (année, matériaux, dimensions, prix, description, poème) est facultatif.
3. **La première photo sert de vignette** : choisir la plus belle, de face.
4. Enregistrer les modifications dans Pages CMS. Elles sont envoyées à GitHub et le site se met à jour en quelques minutes ; le traitement automatique des photos peut ajouter un peu de délai.

Les œuvres s'affichent **par année, les plus récentes en premier**. Une œuvre sans année est placée à la fin.

## Modifier un prix ou un texte
Ouvrir l'œuvre dans la collection **Œuvres**, modifier le prix ou le texte, puis enregistrer les changements dans Pages CMS.

## Retirer une œuvre
Supprimer l'entrée de l'œuvre dans la collection **Œuvres** et enregistrer les changements. Si besoin, Robin peut la remettre.
Une photo qui n'est plus utilisée reste disponible pendant au moins 2 jours. Cela laisse le temps de corriger un oubli ; ensuite, elle peut être supprimée automatiquement lors d'une prochaine mise à jour du site. Pour la conserver, rattachez-la à un contenu dans ce délai.

## Ajouter une nouvelle rubrique (par exemple « Presse » ou « Ateliers »)
1. Ouvrir la collection **Sections libres** et créer une nouvelle entrée.
2. Donner un nom à la section ; ajouter si on veut un texte, des photos, un lien.
3. Enregistrer les changements dans Pages CMS. La rubrique apparaît sur le site et dans le menu, entre les Sculptures et les Expositions.
4. Pour changer l'ordre des rubriques, modifier leur ordre dans la collection si cette option est disponible.

## Sculptures, biographie, expositions
Chacune a sa propre collection dans Pages CMS. Laisser **une ligne vide** entre deux paragraphes. Une rubrique vide n'apparaît pas sur le site.

## Bon à savoir
- Vous pouvez envoyer des photos JPG, JPEG ou PNG sans les convertir vous-même. Après publication, elles sont automatiquement optimisées en WebP (1800 px maximum) et les chemins du site sont mis à jour. Les fichiers d'origine sont supprimés après conversion.
- Les photos qui ne sont rattachées à aucune œuvre ou rubrique restent disponibles pendant au moins 2 jours, puis peuvent être supprimées automatiquement lors d'une prochaine mise à jour du site. Pour conserver une photo, gardez-la rattachée à au moins un contenu.
- En cas d'erreur, rien n'est perdu : toutes les versions sont conservées. Demander à Robin.
- Les messages du formulaire de contact sont envoyés via Web3Forms ; Robin configure l'adresse de réception.
