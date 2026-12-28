---
title: "DROP PROCEDURE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP PROCEDURE</span><div class="supported-versions">Supported Versions: <a href="../18/sql-dropprocedure.html">18</a> / <a href="../17/sql-dropprocedure.html">17</a> / <strong>16</strong> / <a href="../15/sql-dropprocedure.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-droppolicy.html" title="DROP POLICY"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> DROP POLICY</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/sql-dropprocedure.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-droppublication.html" title="DROP PUBLICATION">DROP PUBLICATION <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-DROPPROCEDURE"></a><div class="titlepage"></div><a id="id-1.9.3.124.1" class="indexterm"></a></div>

## <span class="refentrytitle">DROP PROCEDURE</span>

<div class="pgContent"><p>DROP PROCEDURE — supprimer une procédure</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
DROP PROCEDURE [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> [ ( [ [ <em class="replaceable"><code>mode_argument</code></em> ] [ <em class="replaceable"><code>nom_argument</code></em> ] <em class="replaceable"><code>type_argument</code></em> [, ...] ] ) ] [, ...]
    [ CASCADE | RESTRICT ]
  </pre></div>

## Description { id="id-1.9.3.124.5" }

<div class="pgContent"><p>
   <code class="command">DROP PROCEDURE</code> supprime la définition d'une procédure
   existante ou de plusieurs. Pour exécuter cette commande, l'utilisateur doit être le
   propriétaire des procédures. Les types des arguments des procédures
   doivent être spécifiés, car plusieurs procédures différentes peuvent
   coexister avec le même nom et des listes d'arguments différentes.
  </p></div>

## Paramètres { id="id-1.9.3.124.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Ne génère pas d'erreur si la procédure n'existe pas. Une notification
      est fournie dans ce cas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom d'une procédure existante (éventuellement qualifié par le schéma).
     </p></dd><dt><span class="term"><em class="replaceable"><code>mode_argument</code></em></span></dt><dd><p>
      Le mode d'un argument : <code class="literal">IN</code>, <code class="literal">OUT</code>,
      <code class="literal">INOUT</code> ou <code class="literal">VARIADIC</code>.
      Si non précisé, le défaut est <code class="literal">IN</code> (mais voir ci-dessous).
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_arg</code></em></span></dt><dd><p>
      Le nom d'un argument.
      Notez que <code class="command">DROP PROCEDURE</code> ne fait pas vraiment
      attention aux noms des arguments, puisqu'il n'a besoin que des types
      des arguments pour déterminer la procédure.
     </p></dd><dt><span class="term"><em class="replaceable"><code>type_argument</code></em></span></dt><dd><p>
      Les types de données des arguments de la procédure (éventuellement
      qualifiés par le schéma), s'il y en a.
      Voir ci-dessous pour les détails.
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code></span></dt><dd><p>
      Supprime automatiquement les objets qui dépendent de la
      procédure, puis à leur tour tous les objets qui dépendent de ces objets.
      (voir <a class="xref" href="ddl-depend.html" title="5.14. Gestion des dépendances">Section 5.14</a>).
     </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      Refuse de supprimer une procédure si un objet en dépend.
      C'est le comportement par défaut.
     </p></dd></dl></div></div>

## Notes { id="SQL-DROPPROCEDURE-NOTES" }

<div class="pgContent"><p>
   S'il n'existe qu'une seule procédure de ce nom, la liste d'arguments est
   omise. Omettez aussi les parenthèses dans ce cas.
  </p><p>
   Dans <span class="productname">PostgreSQL</span>, il est suffisant de lister les
   arguments enentrée(en incluant arguments <code class="literal">INOUT</code>) parce
   qu'il n'est pas autorisé que deux routines qui partagent le même nom aient
   la même liste d'arguments en entrée. De plus, la commande
   <code class="command">DROP</code> ne vérifiera pas que vous avez écrit les arguments
   <code class="literal">OUT</code> correctement ; donc tout argument
   explicitement marqué <code class="literal">OUT</code> n'est que du bruit. Les
   indiquer est recommandé par cohérence avec la commande
   <code class="command">CREATE</code>.
  </p><p>
   Par compatibilité avec le standard SQL, il est aussi autorisé d'écrire tous
   les types de données des arguments (en incluant les arguments
   <code class="literal">OUT</code>) sans marqueurs <em class="replaceable"><code>argmode</code></em>. Quand c'est fait, les types des
   arguments <code class="literal">OUT</code> de la procédure
   <span class="emphasis"><em>seront</em></span> vérifiés avec lacommande. Cette provision crée
   une ambiguité, dans le fait que, quand la liste d'arguments ne contient
   aucun marqueurs <em class="replaceable"><code>argmode</code></em>, il
   n'est pas clair de savoir quel règle suivre. La commande
   <code class="command">DROP</code> tentera une recherche dans les deux sens et
   renverra une erreur si deux procédures différentes sont trouvées. Pour
   éviter le risque d'une telle ambiguité, il est recommandé d'écrire des
   marqueurs <code class="literal">IN</code> explicitement plutôt que de les laisser
   par défaut, forçant l'utilisation de l'interprétation traditionnelle de
   <span class="productname">PostgreSQL</span>.
  </p><p>
   Les règles de recherche sont aussi utilisées par d'autres commandes qui
   agissent sur les procédures existantes, par exemple <code class="command">ALTER
   PROCEDURE</code> et <code class="command">COMMENT ON PROCEDURE</code>.
  </p></div>

## Exemples { id="SQL-DROPPROCEDURE-EXAMPLES" }

<div class="pgContent"><p>
   S'il n'existe qu'une seule procédure <code class="literal">do_db_maintenance</code>,
   cette commande est suffisante pour la supprimer :
</p></div>

```sql
DROP PROCEDURE do_db_maintenance;
```

<div class="pgContent"><p>
  </p><p>
   Étant donné cette définition de procédure :
</p></div>

```sql
CREATE PROCEDURE do_db_maintenance(IN target_schema text, OUT results text) ...
```

<div class="pgContent"><p>
   n'importe laquelle de ces commandes pourrait la supprimer :
</p></div>

```sql
DROP PROCEDURE do_db_maintenance();
DROP PROCEDURE do_db_maintenance(IN target_schema text, OUT results text);
DROP PROCEDURE do_db_maintenance(IN text, OUT text);
DROP PROCEDURE do_db_maintenance(IN text);
DROP PROCEDURE do_db_maintenance(text);
DROP PROCEDURE do_db_maintenance(text, text);  -- potentially ambiguous
```

<div class="pgContent"><p>
   Néanmoins, le dernier exemple serait ambigu s'il existait aussi, disons :
</p></div>

```sql
CREATE PROCEDURE do_db_maintenance(IN target_schema text, IN options text) ...
```

<div class="pgContent"><p>
  </p></div>

## Compatibilité { id="SQL-DROPPROCEDURE-COMPATIBILITY" }

<div class="pgContent"><p>
   Cette commande se conforme au standard SQL, avec les extensions
   <span class="productname">PostgreSQL</span> suivantes :
   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>Le standard n'autorise qu'une seule procédure supprimée par commande.
     </p></li><li class="listitem"><p>L'option <code class="literal">IF EXISTS</code> est une extension.</p></li><li class="listitem"><p>
      La capacité de spécifier les modes et noms des arguments est une
      extension, et les règles de recherche diffèrent lorsque les modes sont
      fournis.
     </p></li></ul></div><p>
  </p></div>

## Voir aussi { id="id-1.9.3.124.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createprocedure.html" title="CREATE PROCEDURE"><span class="refentrytitle">CREATE PROCEDURE</span></a>, <a class="xref" href="sql-alterprocedure.html" title="ALTER PROCEDURE"><span class="refentrytitle">ALTER PROCEDURE</span></a>, <a class="xref" href="sql-dropfunction.html" title="DROP FUNCTION"><span class="refentrytitle">DROP FUNCTION</span></a>, <a class="xref" href="sql-droproutine.html" title="DROP ROUTINE"><span class="refentrytitle">DROP ROUTINE</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-droppolicy.html" title="DROP POLICY"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> DROP POLICY</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/sql-dropprocedure.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-droppublication.html" title="DROP PUBLICATION">DROP PUBLICATION <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/sql-dropprocedure.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/drop_procedure.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
