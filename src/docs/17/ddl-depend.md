---
title: "5.15. Gestion des dépendances"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="ddl.html">Définition des données</a></span> » <span class="breadcrumb-node">Gestion des dépendances</span><div class="supported-versions">Supported Versions: <a href="../18/ddl-depend.html">18</a> / <strong>17</strong> / <a href="../16/ddl-depend.html">16</a> / <a href="../15/ddl-depend.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="ddl-others.html" title="5.14. Autres objets de la base de données">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="ddl.html" title="Chapitre 5. Définition des données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="dml.html" title="Chapitre 6. Manipulation de données">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">5.14. Autres objets de la base de données </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 6. Manipulation de données</td></tr></table></div></div>

## 5\.15\. Gestion des dépendances { id="DDL-DEPEND" }

<div class="pgContent"><a id="id-1.5.4.17.2" class="indexterm"></a><a id="id-1.5.4.17.3" class="indexterm"></a><p>
   Lorsque des structures de base complexes sont créées et qu'ils impliquent
   beaucoup de tables avec des contraintes de clés étrangères, des vues, des
   triggers, des fonctions, etc., un réseau de dépendances entre les objets
   est implicitement créé. Par exemple, une table avec une contrainte de clé
   étrangère dépend de la table à laquelle elle fait référence.
  </p><p>
   Pour garantir l'intégrité de la structure entière de la base,
   <span class="productname">PostgreSQL</span> s'assure qu'un objet dont d'autres
   objets dépendent ne peut pas être supprimé. Ainsi, toute tentative de
   suppression de la table des produits utilisée dans la <a class="xref" href="ddl-constraints.html#DDL-CONSTRAINTS-FK" title="5.5.5. Clés étrangères">Section 5.5.5</a>, sachant que la table des commandes en
   dépend, lève un message d'erreur comme celui-ci :

   </p><pre class="screen">DROP TABLE produits;

ERROR:  cannot drop table produits because other objects depend on it
DETAIL:  constraint commandes_no_produit_fkey on table commandes depends on table produits
HINT:  Use DROP ... CASCADE to drop the dependent objects too.</pre><p>

   Le message d'erreur contient un indice utile : pour ne pas avoir à
   supprimer individuellement chaque objet dépendant, on peut lancer

   </p><pre class="screen">DROP TABLE produits CASCADE;</pre><p>

   et tous les objets dépendants sont ainsi effacés, comme tous les objets
   dépendant de ces derniers, récursivement. Dans ce cas, la table des
   commandes n'est pas supprimée, mais seulement la contrainte de clé
   étrangère. Elle s'arrête là, car rien ne dépend d'une contrainte de clé
   étrangère. (Pour vérifier ce que fait <code class="command">DROP ... CASCADE</code>,
   on peut lancer <code class="command">DROP</code> sans <code class="literal">CASCADE</code> et
   lire les messages <code class="literal">DETAIL</code>.)
  </p><p>
   Pratiquement toutes les commandes <code class="command">DROP</code> dans
   <span class="productname">PostgreSQL</span> supportent l'utilisation de
   <code class="literal">CASCADE</code>. La nature des dépendances est évidemment
   fonction de la nature des objets. On peut aussi écrire
   <code class="literal">RESTRICT</code> au lieu de <code class="literal">CASCADE</code> pour
   obtenir le comportement par défaut, à savoir interdire les suppressions
   d'objets dont dépendent d'autres objets.
  </p><div class="note"><h3 class="title">Note</h3><p>
    D'après le standard SQL, il est nécessaire d'indiquer
    <code class="literal">RESTRICT</code> ou <code class="literal">CASCADE</code> dans une
    commande <code class="command">DROP</code>. Aucun système de base de données ne
    force cette règle, en réalité, mais le choix du comportement par défaut,
    <code class="literal">RESTRICT</code> ou <code class="literal">CASCADE</code>, varie suivant
    le système.
   </p></div><p>
   Si une commande <code class="command">DROP</code> liste plusieurs objets,
   <code class="literal">CASCADE</code> est seulement requis quand il existe des
   dépendances en dehors du groupe spécifié. Par exemple, en indiquant
   <code class="literal">DROP TABLE tab1, tab2</code>, l'existence d'une clé étrangère
   référençant <code class="literal">tab1</code> à partir de <code class="literal">tab2</code> ne
   signifie pas que <code class="literal">CASCADE</code> est nécessaire pour réussir.
  </p><p>
   Pour les fonctions définies par les utilisateurs,
   <span class="productname">PostgreSQL</span> trace les dépendances associées avec
   les propriétés de la fonction visibles en externe, comme les types de
   données des arguments et du résultat. Par contre, il ne trace
   <span class="emphasis"><em>pas</em></span> les dépendances seulement connues en examinant le
   corps de la fonction. Par exemple :

   </p><pre class="programlisting">CREATE TYPE rainbow AS ENUM ('red', 'orange', 'yellow',
                             'green', 'blue', 'purple');

CREATE TABLE my_colors (color rainbow, note text);

CREATE FUNCTION get_color_note (rainbow) RETURNS text AS
  'SELECT note FROM my_colors WHERE color = $1'
  LANGUAGE SQL;</pre><p>

   (Voir <a class="xref" href="xfunc-sql.html" title="36.5. Fonctions en langage de requêtes (SQL)">Section 36.5</a> pour une explication sur les fonctions en
   SQL.) <span class="productname">PostgreSQL</span> aura connaissance du fait que
   la fonction <code class="function">get_color_note</code> dépend du type
   <code class="type">rainbow</code> : supprimer ce type de données forcera la
   suppression de la fonction parce que le type de son argument ne serait
   plus défini. Mais <span class="productname">PostgreSQL</span> ne considérera pas
   que la fonction <code class="function">get_color_note</code> dépende de la table
   <code class="structname">my_colors</code>, et donc ne supprimera pas la fonction
   si la table est supprimée. Bien qu'il y ait des inconvénients à cette
   approche, il y a aussi des avantages. La fonction est toujours valide
   d'une certaine façon si la table est manquante, bien que son exécution
   causera une erreur. Créer une nouvelle table de même nom permettra à la
   fonction d'être valide de nouveau.
  </p></div>
