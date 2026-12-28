---
title: "ALTER FUNCTION"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER FUNCTION</span><div class="supported-versions">Supported Versions: <a href="../18/sql-alterfunction.html">18</a> / <a href="../17/sql-alterfunction.html">17</a> / <strong>16</strong> / <a href="../15/sql-alterfunction.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-alterforeigntable.html" title="ALTER FOREIGN TABLE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER FOREIGN TABLE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/sql-alterfunction.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-altergroup.html" title="ALTER GROUP">ALTER GROUP <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-ALTERFUNCTION"></a><div class="titlepage"></div><a id="id-1.9.3.14.1" class="indexterm"></a></div>

## <span class="refentrytitle">ALTER FUNCTION</span>

<div class="pgContent"><p>ALTER FUNCTION — Modifier la définition d'une fonction</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
ALTER FUNCTION <em class="replaceable"><code>nom</code></em> [ ( [ [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [, ...] ] ) ]
     <em class="replaceable"><code>action</code></em> [ ... ] [ RESTRICT ]
ALTER FUNCTION <em class="replaceable"><code>nom</code></em> [ ( [ [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [, ...] ] ) ]
     REnom TO <em class="replaceable"><code>nouveau_nom</code></em>
ALTER FUNCTION <em class="replaceable"><code>nom</code></em> [ ( [ [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [, ...] ] ) ]
     OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER FUNCTION <em class="replaceable"><code>nom</code></em> [ ( [ [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [, ...] ] ) ]
     SET SCHEMA <em class="replaceable"><code>nouveau_schéma</code></em>
ALTER FUNCTION <em class="replaceable"><code>nom</code></em> [ ( [ [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [, ...] ] ) ]
     [ NO ] DEPENDS ON EXTENSION <em class="replaceable"><code>nom_extension</code></em>

<span class="phrase">où <em class="replaceable"><code>action</code></em> peut être :</span>

    CALLED ON NULL INPUT | RETURNS NULL ON NULL INPUT | STRICT
    IMMUTABLE | STABLE | VOLATILE
    [ NOT ] LEAKPROOF
    [ EXTERNAL ] SECURITY INVOKER | [ EXTERNAL ] SECURITY DEFINER
    PARALLEL { UNSAFE | RESTRICTED | SAFE }
    COST <em class="replaceable"><code>cout_exécution</code></em>
    ROWS <em class="replaceable"><code>nb_lignes_résultat</code></em>
    SUPPORT <em class="replaceable"><code>support_function</code></em>
    SET <em class="replaceable"><code>paramètre</code></em> { TO | = } { <em class="replaceable"><code>valeur</code></em> | DEFAULT }
    SET <em class="replaceable"><code>paramètre</code></em> FROM CURRENT
    RESET <em class="replaceable"><code>paramètre</code></em>
    RESET ALL
  </pre></div>

## Description { id="id-1.9.3.14.5" }

<div class="pgContent"><p>
   <code class="command">ALTER FUNCTION</code> modifie la définition d'une fonction.
  </p><p>
   Seul le propriétaire de la fonction peut utiliser <code class="command">ALTER
   FUNCTION</code>. Le droit <code class="literal">CREATE</code> sur le nouveau schéma
   est requis pour pouvoir changer le schéma de la fonction.
   Pour modifier le propriétaire, vous devez être capable d'utiliser
   <code class="literal">SET ROLE</code> vers le nouveau rôle propriétaire, et ce rôle doit
   avoir le droit <code class="literal">CREATE</code> sur le schéma de la fonction.
   Ces restrictions
   assurent que la modification du propriétaire n'a pas d'effets autres que ceux
   obtenus par la suppression et la re-création de la fonction ; toutefois,
   un superutilisateur peut modifier le propriétaire de n'importe quelle
   fonction.
  </p></div>

## Paramètres { id="id-1.9.3.14.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom de la fonction (potentiellement qualifié du nom du schéma).  Si
      aucune liste d'argument n'est spécifiée, le nom doit être unique dans son
      schéma.
     </p></dd><dt><span class="term"><em class="replaceable"><code>modearg</code></em></span></dt><dd><p>
      Le mode d'un argument : <code class="literal">IN</code>,
      <code class="literal">OUT</code>, <code class="literal">INOUT</code> ou
      <code class="literal">VARIADIC</code>. En cas d'omission, la valeur par défaut est
      <code class="literal">IN</code>. <code class="command">ALTER FUNCTION</code> ne tient pas
      compte des arguments <code class="literal">OUT</code>, car seuls les arguments en
      entrée sont nécessaire pour déterminer l'identité de la fonction. Les
      arguments <code class="literal">IN</code>, <code class="literal">INOUT</code> et
      <code class="literal">VARIADIC</code> sont donc suffisants.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nomarg</code></em></span></dt><dd><p>
      Le nom d'un argument. <code class="command">ALTER FUNCTION</code> ne tient pas
      compte des noms des arguments, car seuls les types de données des
      arguments sont nécessaires pour déterminer l'identité d'une fonction.
     </p></dd><dt><span class="term"><em class="replaceable"><code>typearg</code></em></span></dt><dd><p>
      Le type de données d'un argument de la fonction (éventuellement qualifié
      du nom du schéma).
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
      Le nouveau nom de la fonction.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_propriétaire</code></em></span></dt><dd><p>
      Le nouveau propriétaire de la fonction. Si cette fonction est marquée
      <code class="literal">SECURITY DEFINER</code>, elle s'exécute par la suite sous
      cette identité.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_schéma</code></em></span></dt><dd><p>
      Le nouveau schéma de la fonction.
     </p></dd><dt><span class="term"><code class="literal">DEPENDS ON EXTENSION <em class="replaceable"><code>nom_extension</code></em></code><br /></span><span class="term"><code class="literal">NO DEPENDS ON EXTENSION <em class="replaceable"><code>nom_extension</code></em></code></span></dt><dd><p>
      Cette clause marque la fonction comme dépendante de l'extension ou comme
      indépendante de l'extension si le mot-clé <code class="literal">NO</code> est
      ajouté. Une fonction dépendante d'une extension est supprimée quand
      l'extension est supprimée, même si la clause <code class="literal">CASCADE</code>
      n'est pas indiquée. Une fonction peut dépendre de plusieurs extensions, et
      est supprimé quand une de ces extensions est supprimée.
     </p></dd><dt><span class="term"><code class="literal">CALLED ON NULL INPUT</code><br /></span><span class="term"><code class="literal">RETURNS NULL ON NULL INPUT</code><br /></span><span class="term"><code class="literal">STRICT</code></span></dt><dd><p>
      <code class="literal">CALLED ON NULL INPUT</code> modifie la fonction pour qu'elle
      puisse être appelée avec des arguments NULL.  <code class="literal">RETURNS NULL ON
      NULL INPUT</code> et <code class="literal">STRICT</code> modifie la fonction pour
      qu'elle ne soit pas appelée si un des arguments est NULL ; un
      résultat NULL est alors automatiquement déterminé. Voir <a class="xref" href="sql-createfunction.html" title="CREATE FUNCTION"><span class="refentrytitle">CREATE FUNCTION</span></a> pour plus d'informations.
     </p></dd><dt><span class="term"><code class="literal">IMMUTABLE</code><br /></span><span class="term"><code class="literal">STABLE</code><br /></span><span class="term"><code class="literal">VOLATILE</code></span></dt><dd><p>
      Modifie la volatilité de la fonction. Voir <a class="xref" href="sql-createfunction.html" title="CREATE FUNCTION"><span class="refentrytitle">CREATE FUNCTION</span></a> pour plus d'informations.
     </p></dd><dt><span class="term"><code class="literal">[<span class="optional"> EXTERNAL </span>] SECURITY INVOKER</code><br /></span><span class="term"><code class="literal">[<span class="optional"> EXTERNAL </span>] SECURITY DEFINER</code></span></dt><dd><p>
      Précise si la fonction doit être appelée avec les droits de l'utilisateur
      qui l'a créée.  Le mot clé <code class="literal">EXTERNAL</code>, ignoré, existe
      pour des raisons de compatibilité SQL. Voir <a class="xref" href="sql-createfunction.html" title="CREATE FUNCTION"><span class="refentrytitle">CREATE FUNCTION</span></a> pour plus d'informations.
     </p></dd><dt><span class="term"><code class="literal">PARALLEL</code></span></dt><dd><p>
      Indique si la fonction peut être exécutée en parallèle. Voir <a class="xref" href="sql-createfunction.html" title="CREATE FUNCTION"><span class="refentrytitle">CREATE FUNCTION</span></a> pour les détails.
     </p></dd><dt><span class="term"><code class="literal">LEAKPROOF</code></span></dt><dd><p>
      Indique si la fonction doit être considérée comme étant étanche
      (<span class="foreignphrase"><em class="foreignphrase">leakproof</em></span>). Voir <a class="xref" href="sql-createfunction.html" title="CREATE FUNCTION"><span class="refentrytitle">CREATE FUNCTION</span></a> pour plus d'informations.
     </p></dd><dt><span class="term"><code class="literal">COST</code> <em class="replaceable"><code>cout_execution</code></em></span></dt><dd><p>
      Modifie l'estimation du coût d'exécution de la fonction. Voir <a class="xref" href="sql-createfunction.html" title="CREATE FUNCTION"><span class="refentrytitle">CREATE FUNCTION</span></a> pour plus d'informations.
     </p></dd><dt><span class="term"><code class="literal">ROWS</code> <em class="replaceable"><code>nb_lignes_resultat</code></em></span></dt><dd><p>
      Modifie l'estimation du nombre de lignes renvoyées par une fonction SRF.
      Voir <a class="xref" href="sql-createfunction.html" title="CREATE FUNCTION"><span class="refentrytitle">CREATE FUNCTION</span></a> pour plus d'informations.
     </p></dd><dt><span class="term"><code class="literal">SUPPORT</code> <em class="replaceable"><code>support_function</code></em></span></dt><dd><p>
      Fournit une fonction de support de planification utilisable pour cette
      fonction. Voir <a class="xref" href="xfunc-optimization.html" title="38.11. Informations d'optimisation de fonction">Section 38.11</a> pour plus
      d'informations. Il faut être superutilisateur pour utiliser cette
      option.
     </p><p>
      Cette option ne peut pas être utilisée pour supprimer la fonction de
      support, parce qu'elle doit indiquer une nouvelle fonction de support. Si
      vous avez besoin de faire cela, utilisez <code class="command">CREATE OR REPLACE
      FUNCTION</code>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>paramètre</code></em><br /></span><span class="term"><em class="replaceable"><code>valeur</code></em></span></dt><dd><p>
      Ajoute ou modifie l'initialisation d'un paramètre de configuration lorsque
      la fonction est appelée. Si <em class="replaceable"><code>valeur</code></em> est
      <code class="literal">DEFAULT</code> ou, de façon équivalente, si
      <code class="literal">RESET</code> est utilisé, le paramètre local de la fonction
      est supprimée pour que la fonction s'exécute avec la valeur par défaut du
      paramètre. Utiliser <code class="literal">RESET ALL</code> supprime tous les valeurs
      spécifiques des paramètres pour cette fonction. <code class="literal">SET FROM
      CURRENT</code> sauvegarde la valeur actuelle du paramètre quand
      <code class="command">ALTER FUNCTION</code> est exécuté comme valeur à appliquer
      lors de l'exécution de la fonction.
     </p><p>
      Voir <a class="xref" href="sql-set.html" title="SET"><span class="refentrytitle">SET</span></a> et <a class="xref" href="runtime-config.html" title="Chapitre 20. Configuration du serveur">Chapitre 20</a> pour
      plus d'informations sur les noms des paramètres et les valeurs autorisés.
     </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      Ignoré, présent pour des raisons de conformité avec le standard SQL.
     </p></dd></dl></div></div>

## Exemples { id="id-1.9.3.14.7" }

<div class="pgContent"><p>
   Renommer la fonction <code class="literal">sqrt</code> pour le type
   <code class="type">integer</code> en <code class="literal">square_root</code> :
   </p></div>

```sql
ALTER FUNCTION sqrt(integer) RENAME TO square_root;
   
```

<div class="pgContent"><p>
  </p><p>
   Changer le propriétaire de la fonction <code class="literal">sqrt</code> pour le type
   <code class="type">integer</code> en <code class="literal">joe</code> :
   </p></div>

```sql
ALTER FUNCTION sqrt(integer) OWNER TO joe;
   
```

<div class="pgContent"><p>
  </p><p>
   Modifier le schéma de la fonction <code class="literal">sqrt</code> du type
   <code class="type">integer</code> par <code class="literal">maths</code> :
   </p></div>

```sql
ALTER FUNCTION sqrt(integer) SET SCHEMA maths;
   
```

<div class="pgContent"><p>
  </p><p>
   Pour marquer la fonction <code class="literal">sqrt</code> du type <code class="type">integer</code>
   comme dépendant de l'extension <code class="literal">mathlib</code> :
   </p></div>

```sql
ALTER FUNCTION sqrt(integer) DEPENDS ON EXTENSION mathlib;
   
```

<div class="pgContent"><p>
  </p><p>
   Pour ajuster automatiquement le chemin de recherche des schémas pour une
   fonction :
   </p></div>

```sql
ALTER FUNCTION verifie_motdepasse(text) SET search_path = admin, pg_temp;
   
```

<div class="pgContent"><p>
  </p><p>
   Pour désactiver le paramètre <code class="varname">search_path</code> d'une
   fonction :
   </p></div>

```sql
ALTER FUNCTION verifie_motdepasse(text) RESET search_path;
   
```

<div class="pgContent"><p>
   La fonction s'exécutera maintenant avec la valeur de la session pour cette
   variable.
  </p></div>

## Compatibilité { id="id-1.9.3.14.8" }

<div class="pgContent"><p>
   La compatibilité de cette instruction avec l'instruction <code class="command">ALTER
   FUNCTION</code> du standard SQL est partielle. Le standard autorise la
   modification d'un plus grand nombre de propriétés d'une fonction mais ne
   laisse pas la possibilité de renommer une fonction, de placer le commutateur
   <code class="literal">SECURITY DEFINER</code> sur la fonction, d'y attacher des valeurs
   de paramètres ou d'en modifier le propriétaire, le schéma ou la volatilité.
   Le standard requiert le mot clé <code class="literal">RESTRICT</code> ; il est
   optionnel avec <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="id-1.9.3.14.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createfunction.html" title="CREATE FUNCTION"><span class="refentrytitle">CREATE FUNCTION</span></a>, <a class="xref" href="sql-dropfunction.html" title="DROP FUNCTION"><span class="refentrytitle">DROP FUNCTION</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-alterforeigntable.html" title="ALTER FOREIGN TABLE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER FOREIGN TABLE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/sql-alterfunction.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-altergroup.html" title="ALTER GROUP">ALTER GROUP <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/sql-alterfunction.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/alter_function.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
