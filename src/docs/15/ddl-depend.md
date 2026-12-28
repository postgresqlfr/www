---
title: "5.14. Gestion des dépendances"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="ddl.html">Définition des données</a></span> » <span class="breadcrumb-node">Gestion des dépendances</span><div class="supported-versions">Supported Versions: <a href="../18/ddl-depend.html">18</a> / <a href="../17/ddl-depend.html">17</a> / <a href="../16/ddl-depend.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="ddl-others.html" title="5.13. Autres objets de la base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 5.13. Autres objets de la base de données</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="ddl.html" title="Chapitre 5. Définition des données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/ddl-depend.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="dml.html" title="Chapitre 6. Manipulation de données">Chapitre 6. Manipulation de données <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 5\.14\. Gestion des dépendances { id="DDL-DEPEND" }

<div class="pgContent"><a id="id-1.5.4.16.2" class="indexterm"></a><a id="id-1.5.4.16.3" class="indexterm"></a><p>
   Lorsque des structures de base complexes sont créées et qu'ils impliquent
   beaucoup de tables avec des contraintes de clés étrangères, des vues, des
   triggers, des fonctions, etc., un réseau de dépendances entre les objets
   est implicitement créé. Par exemple, une table avec une contrainte de clé
   étrangère dépend de la table à laquelle elle fait référence.
  </p><p>
   Pour garantir l'intégrité de la structure entière de la base,
   <span class="productname">PostgreSQL</span> s'assure qu'un objet dont d'autres
   objets dépendent ne peut pas être supprimé. Ainsi, toute tentative de
   suppression de la table des produits utilisée dans la <a class="xref" href="ddl-constraints.html#DDL-CONSTRAINTS-FK" title="5.4.5. Clés étrangères">Section 5.4.5</a>, sachant que la table des commandes en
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
   Pour les fonctions définies par les utilisateurs ou les procédures dont
   le corps est défini comme une chaîne,
   <span class="productname">PostgreSQL</span> trace les dépendances associées avec
   les propriétés de la fonction visibles en externe, comme les types de
   données des arguments et du résultat. Par contre, il ne trace
   <span class="emphasis"><em>pas</em></span> les dépendances seulement connues en examinant le
   corps de la fonction. Par exemple :

   </p></div>

```sql
CREATE TYPE rainbow AS ENUM ('red', 'orange', 'yellow',
                             'green', 'blue', 'purple');

CREATE TABLE my_colors (color rainbow, note text);

CREATE FUNCTION get_color_note (rainbow) RETURNS text AS
  'SELECT note FROM my_colors WHERE color = $1'
  LANGUAGE SQL;
```

<div class="pgContent"><p>

   (Voir <a class="xref" href="xfunc-sql.html" title="38.5. Fonctions en langage de requêtes (SQL)">Section 38.5</a> pour une explication sur les fonctions en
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
  </p><p>
   D'un autre côté, pour une fonction en langage SQL ou une procédure dont
   le corps est écrit dans un style SQL, le corps est analysé à la création
   de la fonction et toutes les dépendances reconnues par l'analyseur
   sont enregistrées. De ce fait, si nous écrivons la fonction ci-dessus
   ainsi :

</p></div>

```sql
CREATE FUNCTION get_color_note (rainbow) RETURNS text
BEGIN ATOMIC
  SELECT note FROM my_colors WHERE color = $1;
END;
```

<div class="pgContent"><p>

   alors la dépendance de la fonction avec la table
   <code class="structname">my_colors</code> sera connu et respecté par
   une instruction <code class="command">DROP</code>.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="ddl-others.html" title="5.13. Autres objets de la base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 5.13. Autres objets de la base de données</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="ddl.html" title="Chapitre 5. Définition des données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/ddl-depend.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="dml.html" title="Chapitre 6. Manipulation de données">Chapitre 6. Manipulation de données <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/ddl-depend.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ddl.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
