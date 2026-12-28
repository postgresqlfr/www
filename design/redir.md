# redir

> **Évolution future** : rien de ce qui suit n'est mis en place pour l'instant.
> Aujourd'hui, `src/docs/current` est un lien symbolique vers `src/docs/19`
> (voir docs.md).

## Problème

Zensical suit le lien symbolique `src/docs/current` et recopie toute la doc 19
dans `site/docs/current/` : environ 1 150 pages en double (sur ~8 400 pages
générées).

* le build et le site publié sont plus lourds ;
* les moteurs de recherche risquent d'indexer chaque page deux fois.

## Contrainte : GitHub Pages

Le site est servi par GitHub Pages, qui ne permet aucune redirection côté
serveur : pas de fichier `_redirects` ni `.htaccess`, pas de règle de
réécriture, pas de code HTTP 301. La seule page servie pour une URL
inexistante est une page `404.html` personnalisée.

Les redirections ne peuvent donc se faire que côté client.

## Options étudiées

| Option | Principe | Avantages | Inconvénients |
| ------ | -------- | --------- | ------------- |
| A. Plugin `redirects` de Zensical | plugin natif (compatible mkdocs-redirects) : une petite page `<meta refresh>` + lien canonique par URL redirigée | rien à réinventer, chaque URL `current/foo.html` fonctionne | pas de jokers : 1 150 entrées `redirect_maps` à générer dans `zensical.toml`, à refaire à chaque nouvelle version |
| B. Script dans la page 404 | `overrides/404.html` réécrit `/docs/current/…` en `/docs/19/…` (ancre conservée) | une seule règle, aucune page en double | code HTTP 404 avant la redirection, ne marche pas sans JavaScript (pas de doublon indexé, ce qui est plutôt un avantage) |
| C. A pour l'accueil, B pour le reste | une seule entrée `redirect_maps` + le script 404 pour les pages profondes | `/docs/current/` marche sans JavaScript, configuration minimale | deux mécanismes |

## Solution retenue : C

* `make trad` ne crée plus le lien symbolique `src/docs/current`.
* `zensical.toml` active le plugin `redirects` avec une seule entrée :

  ```toml
  [project.plugins.redirects.redirect_maps]
  "docs/current/index.md" = "docs/19/index.md"
  ```

* `overrides/404.html` ajoute un petit script : si l'URL commence par
  `/docs/current/`, elle est remplacée par `/docs/<version courante>/` en
  gardant la page et l'ancre (`location.replace`) ; sinon la page 404
  habituelle s'affiche.
* le numéro de la version courante est défini une seule fois dans
  `zensical.toml` (`extra.docs_current = "19"`) et lu par le template 404.
  La redirection de l'accueil doit être mise à jour en même temps, à chaque
  nouvelle version.

Note : GitHub Pages ne sert la page 404 personnalisée qu'à la racine du site,
ce qui est le cas avec un domaine personnalisé (`site_url =
https://www.postgresql.fr/`).
