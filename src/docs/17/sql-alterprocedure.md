---
title: "ALTER PROCEDURE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER PROCEDURE</span><div class="supported-versions">Supported Versions: <a href="../18/sql-alterprocedure.html">18</a> / <strong>17</strong> / <a href="../16/sql-alterprocedure.html">16</a> / <a href="../15/sql-alterprocedure.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-alterpolicy.html" title="ALTER POLICY"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER POLICY</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-alterprocedure.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-alterpublication.html" title="ALTER PUBLICATION">ALTER PUBLICATION <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-ALTERPROCEDURE"></a><div class="titlepage"></div><a id="id-1.9.3.24.1" class="indexterm"></a></div>

## <span class="refentrytitle">ALTER PROCEDURE</span>

<div class="pgContent"><p>ALTER PROCEDURE — Modifier la définition d'une procédure</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
ALTER PROCEDURE <em class="replaceable"><code>nom</code></em> [ ( [ [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [, ...] ] ) ]
    <em class="replaceable"><code>action</code></em> [ ... ] [ RESTRICT ]

ALTER PROCEDURE <em class="replaceable"><code>nom</code></em> [ ( [ [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [, ...] ] ) ]
    RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>

ALTER PROCEDURE <em class="replaceable"><code>nom</code></em> [ ( [ [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [, ...] ] ) ]
    OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }

ALTER PROCEDURE <em class="replaceable"><code>nom</code></em> [ ( [ [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [, ...] ] ) ]
    SET SCHEMA <em class="replaceable"><code>nouveau_schéma</code></em>

ALTER PROCEDURE <em class="replaceable"><code>nom</code></em> [ ( [ [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [, ...] ] ) ]
    [ NO ] DEPENDS ON EXTENSION <em class="replaceable"><code>nom_extension</code></em>

<span class="phrase">où <em class="replaceable"><code>action</code></em> fait partie
de :</span>

    [ EXTERNAL ] SECURITY INVOKER | [ EXTERNAL ] SECURITY DEFINER
    SET <em class="replaceable"><code>paramètre_de_configuration</code></em> { TO | = } { <em class="replaceable"><code>valeur</code></em> | DEFAULT }
    SET <em class="replaceable"><code>paramètre_de_configuration</code></em> FROM CURRENT
    RESET <em class="replaceable"><code>paramètre_de_configuration</code></em>
    RESET ALL
  </pre></div>

## Description { id="id-1.9.3.24.5" }

<div class="pgContent"><p>
   <code class="command">ALTER PROCEDURE</code> modifie la définition d'une procédure.
  </p><p>
   Seul le propriétaire de la procédure peut utiliser <code class="command">ALTER
   PROCEDURE</code>.  Le droit <code class="literal">CREATE</code> sur le nouveau
   schéma est requis pour pouvoir changer le schéma de la procédure.
   Pour modifier le propriétaire, vous devez être capable d'utiliser
   <code class="literal">SET ROLE</code> vers le nouveau rôle propriétaire, et ce rôle
   doit avoir le droit <code class="literal">CREATE</code> sur le schéma de la procédure.
   Ces restrictions
   assurent que la modification du propriétaire n'a pas d'effets autres que ceux
   obtenus par la suppression et la re-création de la procédure ;
   toutefois, un superutilisateur peut modifier le propriétaire de n'importe
   quelle procédure.
  </p></div>

## Paramètres { id="id-1.9.3.24.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom d'une procédure existante (éventuellement qualifié par le schéma).
      Si aucune liste d'arguments n'est spécifiée, le nom doit être unique dans
      son schéma.
     </p></dd><dt><span class="term"><em class="replaceable"><code>mode_arg</code></em></span></dt><dd><p>
      Le mode d'un argument : <code class="literal">IN</code>,
      <code class="literal">OUT</code>, <code class="literal">INOUT</code> ou
      <code class="literal">VARIADIC</code>. Si non précisé, le défaut est
      <code class="literal">IN</code>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_arg</code></em></span></dt><dd><p>
      Le nom d'un argument. Notez que <code class="command">ALTER PROCEDURE</code> ne
      fait pas vraiment attention aux noms des arguments, puisqu'il n'a besoin
      que des types des arguments pour déterminer la procédure.
     </p></dd><dt><span class="term"><em class="replaceable"><code>type_arg</code></em></span></dt><dd><p>
      Les types de données des arguments de la procédure (éventuellement
      qualifiés par le schéma), s'il y en a. Voir <a class="xref" href="sql-dropprocedure.html" title="DROP PROCEDURE"><span class="refentrytitle">DROP PROCEDURE</span></a> pour les détails sur comment la procédure
      est recherchée en utilisant les types de données des arguments.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
      Le nouveau nom de la procédure.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_propriétaire</code></em></span></dt><dd><p>
      Le nouveau propriétaire de la procédure. Si cette procédure est marquée
      <code class="literal">SECURITY DEFINER</code>, elle s'exécute par la suite sous
      cette identité.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_schema</code></em></span></dt><dd><p>
      Le nouveau schéma de la procédure.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_extension</code></em></span></dt><dd><p>
      Cette forme marque la procédure comme dépendante de l'extension, ou comme
      indépendante de l'extension si <code class="literal">NO</code> est ajoutée.  Une
      procédure marquée comme dépendante d'une extension est supprimée quand
      l'extension est supprimée même si la cascade n'est pas explicitement
      demandée. Une procédure peut dépendre de plusieurs extensions, et ne sera
      supprimée que quand une de ces extensions est supprimée.
     </p></dd><dt><span class="term"><code class="literal">[<span class="optional"> EXTERNAL </span>] SECURITY INVOKER</code><br /></span><span class="term"><code class="literal">[<span class="optional"> EXTERNAL </span>] SECURITY DEFINER</code></span></dt><dd><p>
      Précise si la procédure doit être appelée avec les droits de l'utilisateur
      qui l'a créée. Le mot clé <code class="literal">EXTERNAL</code>, ignoré, existe
      pour des raisons de compatibilité SQL. Voir <a class="xref" href="sql-createprocedure.html" title="CREATE PROCEDURE"><span class="refentrytitle">CREATE PROCEDURE</span></a> pour plus d'informations.
     </p></dd><dt><span class="term"><em class="replaceable"><code>paramètre_de_configuration</code></em><br /></span><span class="term"><em class="replaceable"><code>valeur</code></em></span></dt><dd><p>
      Ajoute ou modifie l'initialisation d'un paramètre de configuration lorsque
      la procédure est appelée. Si <em class="replaceable"><code>valeur</code></em> est
      <code class="literal">DEFAULT</code> ou, de façon équivalente, si
      <code class="literal">RESET</code> est utilisé, le paramètre local de la procédure
      est supprimé pour que la procédure s'exécute avec la valeur par défaut du
      paramètre. Utiliser <code class="literal">RESET ALL</code> supprime toutes les
      valeurs spécifiques des paramètres pour cette procédure. <code class="literal">SET
      FROM CURRENT</code> sauvegarde la valeur actuelle du paramètre quand
      <code class="command">ALTER PROCEDURE</code> est exécuté comme valeur à appliquer
      lors de l'exécution de la procédure.
     </p><p>
      Voir <a class="xref" href="sql-set.html" title="SET"><span class="refentrytitle">SET</span></a> et <a class="xref" href="runtime-config.html" title="Chapitre 19. Configuration du serveur">Chapitre 19</a> pour
      plus d'informations sur les noms des paramètres et les valeurs autorisés.
     </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      Ignoré, présent pour des raisons de conformité avec le standard SQL.
     </p></dd></dl></div></div>

## Exemples { id="id-1.9.3.24.7" }

<div class="pgContent"><p>
   Renommer la procédure <code class="literal">insert_data</code> ayant deux arguments de
   type <code class="type">integer</code> vers <code class="literal">insert_record</code> :
   </p></div>

```sql
ALTER PROCEDURE insert_data(integer, integer) RENAME TO insert_record;
   
```

<div class="pgContent"><p>
  </p><p>
   Changer le propriétaire de la procédure <code class="literal">insert_data</code> ayant
   deux arguments de type <code class="type">integer</code> vers
   <code class="literal">joe</code> :
   </p></div>

```sql
ALTER PROCEDURE insert_data(integer, integer) OWNER TO joe;
   
```

<div class="pgContent"><p>
  </p><p>
   Changer le schéma de la procédure <code class="literal">insert_data</code> ayant deux
   arguments de type <code class="type">integer</code> par
   <code class="literal">accounting</code> :
   </p></div>

```sql
ALTER PROCEDURE insert_data(integer, integer) SET SCHEMA accounting;
   
```

<div class="pgContent"><p>
  </p><p>
   Marquer la procédure <code class="literal">insert_data(integer, integer)</code> comme
   dépendante de l'extension <code class="literal">myext</code> :
   </p></div>

```sql
ALTER PROCEDURE insert_data(integer, integer) DEPENDS ON EXTENSION myext;
   
```

<div class="pgContent"><p>
  </p><p>
   Pour ajuster automatiquement le chemin de recherche des schémas pour une
   procédure :
   </p></div>

```sql
ALTER PROCEDURE check_password(text) SET search_path = admin, pg_temp;
   
```

<div class="pgContent"><p>
  </p><p>
   Pour désactiver le paramètre <code class="varname">search_path</code> d'une
   procédure :
   </p></div>

```sql
ALTER PROCEDURE check_password(text) RESET search_path;
   
```

<div class="pgContent"><p>
   La procédure s'exécutera maintenant avec la valeur de la session pour cette
   variable.
  </p></div>

## Compatibilité { id="id-1.9.3.24.8" }

<div class="pgContent"><p>
   La compatibilité de cette instruction avec l'instruction <code class="command">ALTER
   PROCEDURE</code> du standard SQL est partielle. Le standard autorise la
   modification d'un plus grand nombre de propriétés d'une procédure mais ne
   laisse pas la possibilité de renommer une procédure, de placer l'option
   <code class="literal">SECURITY DEFINER</code> sur la procédure, d'y attacher des
   valeurs de paramètres ou d'en modifier le propriétaire, le schéma ou la
   volatilité. Le standard requiert le mot clé
   <code class="literal">RESTRICT</code> ; il est optionnel avec
   <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="id-1.9.3.24.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createprocedure.html" title="CREATE PROCEDURE"><span class="refentrytitle">CREATE PROCEDURE</span></a>, <a class="xref" href="sql-dropprocedure.html" title="DROP PROCEDURE"><span class="refentrytitle">DROP PROCEDURE</span></a>, <a class="xref" href="sql-alterfunction.html" title="ALTER FUNCTION"><span class="refentrytitle">ALTER FUNCTION</span></a>, <a class="xref" href="sql-alterroutine.html" title="ALTER ROUTINE"><span class="refentrytitle">ALTER ROUTINE</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-alterpolicy.html" title="ALTER POLICY"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER POLICY</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-alterprocedure.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-alterpublication.html" title="ALTER PUBLICATION">ALTER PUBLICATION <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/sql-alterprocedure.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/alter_procedure.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
