Comment Contribuer
===============================================================================

Vous trouverez ici des

Pré-requis
-------------------------------------------------------------------------------

Pour contribuer, les prérequis sont assez simples, il vous faut:

* git
* [uv](https://docs.astral.sh/uv/getting-started/installation/)

uv installe automatiquement Zensical et les autres dépendances déclarées
dans `pyproject.toml` au premier lancement.


Construire le site
-------------------------------------------------------------------------------

Le site se construit avec `make`, depuis la racine du dépôt :

* `make serve` lance un serveur local sur <http://localhost:8000> et
  recharge les pages à chaque modification dans `src/`. C'est la commande
  à utiliser pour travailler sur le contenu.
* `make site` génère le site complet dans le dossier `site/`, prêt à être
  publié.

Les deux commandes régénèrent d'abord la Planète (`make planete`) à partir
du flux Atom : la page `src/planete/index.md` et la liste des derniers
articles de la page d'accueil, `src/includes/planete_titles.md`. Elles
régénèrent aussi la liste des dernières versions de PostgreSQL
(`make versions`), `src/includes/latest_releases.md`, à partir de
<https://www.postgresql.org/versions.json>.

Si un changement n'apparaît pas, notamment après une modification des scripts
de `custom/scripts/`, relancez une construction complète avec
`PYTHONPATH=custom/scripts uv run zensical build --clean`.



Principes généraux
-------------------------------------------------------------------------------

Le site postgresql.fr est le pendant francophone du site postgresql.org

### Images et icônes

* **Images** : n'utilisez que des images libres de droits, par exemple issues
  de [Pexels](https://www.pexels.com), [Unsplash](https://unsplash.com) ou
  [Wikimedia Commons](https://commons.wikimedia.org) (en respectant la licence
  indiquée). Indiquez la source et l'auteur en commentaire à côté de l'endroit
  où l'image est utilisée. Placez les fichiers dans `src/assets/images/` et
  réduisez-les à une taille raisonnable (1920 px de large au plus pour un
  bandeau).
* **Icônes** : pour décorer les titres, les boutons et les boîtes, utilisez les
  icônes [Font Awesome](https://fontawesome.com/search?ic=free) fournies avec le
  thème, avec la syntaxe `:fontawesome-solid-download:` (ou `-regular-`,
  `-brands-`). Le nom d'une icône est celui affiché sur le site de Font Awesome.


Publier un événement dans l'agenda
-------------------------------------------------------------------------------
  

TODO


Publier un article de blog
-------------------------------------------------------------------------------

TODO


Traduction
-------------------------------------------------------------------------------

TODO

Faire évoluer la structure du site
-------------------------------------------------------------------------------

Voir le contenu du dossier `design` qui contient les specs du site

