---
title: "ALTER DATABASE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER DATABASE</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/sql-alterdatabase.html">17</a> / <a href="../16/sql-alterdatabase.html">16</a> / <a href="../15/sql-alterdatabase.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-alterconversion.html" title="ALTER CONVERSION"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER CONVERSION</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/sql-alterdatabase.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-alterdefaultprivileges.html" title="ALTER DEFAULT PRIVILEGES">ALTER DEFAULT PRIVILEGES <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-ALTERDATABASE"></a><div class="titlepage"></div><a id="id-1.9.3.7.1" class="indexterm"></a></div>

## <span class="refentrytitle">ALTER DATABASE</span>

<div class="pgContent"><p>ALTER DATABASE — Modifier une base de données</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">ALTER DATABASE <em class="replaceable"><code>nom</code></em> [ [ WITH ] <em class="replaceable"><code>option</code></em> [ ... ] ]

<span class="phrase">où <em class="replaceable"><code>option</code></em> peut être :</span>

    ALLOW_CONNECTIONS <em class="replaceable"><code>connexions_autorisées</code></em>
    CONNECTION LIMIT <em class="replaceable"><code>limite_connexion</code></em>
    IS_TEMPLATE <em class="replaceable"><code>est_modèle</code></em>

ALTER DATABASE <em class="replaceable"><code>nom</code></em> RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>
ALTER DATABASE <em class="replaceable"><code>nom</code></em> OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }

ALTER DATABASE <em class="replaceable"><code>nom</code></em> SET TABLESPACE <em class="replaceable"><code>nouveau_tablespace</code></em>

ALTER DATABASE <em class="replaceable"><code>name</code></em> REFRESH COLLATION VERSION

ALTER DATABASE <em class="replaceable"><code>nom</code></em> SET <em class="replaceable"><code>paramètre</code></em> { TO | = } { <em class="replaceable"><code>valeur</code></em> | DEFAULT }
ALTER DATABASE <em class="replaceable"><code>nom</code></em> SET <em class="replaceable"><code>paramètre</code></em> FROM CURRENT
ALTER DATABASE <em class="replaceable"><code>nom</code></em> RESET <em class="replaceable"><code>paramètre</code></em>
ALTER DATABASE <em class="replaceable"><code>nom</code></em> RESET ALL
  </pre></div>

## Description { id="id-1.9.3.7.5" }

<div class="pgContent"><p>
   <code class="command">ALTER DATABASE</code> modifie la définition d'une base de
   données.
  </p><p>
   La première forme modifie certains paramètres d'une base de données (voir
   ci-dessous pour les détails). Seul le propriétaire de la base de données ou
   un superutilisateur peut modifier ces paramètres.
  </p><p>
   La deuxième forme permet de renommer la base. Seul le propriétaire ou un
   superutilisateur peut renommer une base. Un propriétaire qui n'est pas
   superutilisateur doit en outre posséder le droit
   <code class="literal">CREATEDB</code>. La base en cours d'utilisation ne peut pas être
   renommée (on se connectera à une autre base pour réaliser cette opération).
  </p><p>
   La troisième forme change le propriétaire de la base de données.
   Pour modifier le propriétaire, vous devez être capable d'utiliser
   <code class="literal">SET ROLE</code> vers le nouveau rôle propriétaire, et
   vous devez disposer de l'attribut <code class="literal">CREATEDB</code> (les
   superutilisateurs ont automatiquement tous ces droits).
  </p><p>
   La quatrième forme change le tablespace par défaut de la base de données.
   Seuls le propriétaire de la base de données et un superutilisateur peuvent
   le faire. Vous devez aussi avoir le droit <code class="literal">CREATE</code> pour le
   nouveau tablespace. Cette commande déplace physiquement toutes les tables et
   tous les index actuellement dans l'ancien tablespace par défaut de la base de
   données vers le nouveau tablespace. Le nouveau tablespace par défaut doit
   être vide pour cette base de données, et personne ne peut être connecté à la
   base de données. Les tables et index placés dans d'autres tablespaces ne sont
   pas affectés.
   La méthode utilisée pour copier les fichiers vers le nouveau tablespace est
   affectée par le paramètre <a class="xref" href="runtime-config-resource.html#GUC-FILE-COPY-METHOD">file_copy_method</a>.
  </p><p>
   Les formes restantes modifient la valeur par défaut d'un paramètre de
   configuration pour une base <span class="productname">PostgreSQL</span>. Par la
   suite, à chaque fois qu'une nouvelle session est lancée, la valeur spécifique
   devient la valeur par défaut de la session. Les valeurs par défaut de la base
   deviennent les valeurs par défaut de la session. En fait, elles surchargent
   tout paramètre présent dans <code class="filename">postgresql.conf</code> ou indiqué
   sur la ligne de commande de <code class="command">postgres</code>. Seul le propriétaire
   de la base de données ou un superutilisateur peut modifier les valeurs par
   défaut de la session pour une base. Certaines variables ne peuvent pas être
   configurées de cette façon pour une base de données ou peuvent seulement être
   configurées par un superutilisateur.
  </p></div>

## Paramètres { id="id-1.9.3.7.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom de la base dont les attributs sont à modifier.
     </p></dd><dt><span class="term"><em class="replaceable"><code>connexions_autorisées</code></em></span></dt><dd><p>
      Personne ne peut se connecter à cette base de données lorsque cette option
      est à false.
     </p></dd><dt><span class="term"><em class="replaceable"><code>limite_connexion</code></em></span></dt><dd><p>
      Le nombre de connexions concurrentes sur la base de données. -1 signifie
      aucune limite.
     </p></dd><dt><span class="term"><em class="replaceable"><code>est_modèle</code></em></span></dt><dd><p>
      Avec cette option à true, cette base peut être clonée par tout utilisateur
      ayant l'attribut <code class="literal">CREATEDB</code>. À false, seuls les
      superutilisateurs et le propriétaire de la base de données peuvent la
      cloner.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
      Le nouveau nom de la base.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_propriétaire</code></em></span></dt><dd><p>
      Le nouveau propriétaire de la base.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_tablespace</code></em></span></dt><dd><p>
      Le nouveau tablespace par défaut de la base de données.
     </p><p>
      Cette clause ne peut pas être exécutée dans un bloc de transaction.
     </p></dd><dt><span class="term"><code class="literal">REFRESH COLLATION VERSION</code></span></dt><dd><p>
      Met à jour la version de la collation de la base. Voir <a class="xref" href="sql-altercollation.html#SQL-ALTERCOLLATION-NOTES" title="Notes">Notes</a> pour l'historique.
     </p></dd><dt><span class="term"><em class="replaceable"><code>paramètre</code></em><br /></span><span class="term"><em class="replaceable"><code>valeur</code></em></span></dt><dd><p>
      Configure cette valeur comme valeur par défaut de la base pour le
      paramètre de configuration précisée. Si <em class="replaceable"><code>valeur</code></em>
      indique <code class="literal">DEFAULT</code> ou, de façon équivalente, si
      <code class="literal">RESET</code> est utilisé, la configuration en cours pour cette
      base est supprimée, donc la valeur système est utilisée pour les nouvelles
      sessions. Utiliser <code class="literal">RESET ALL</code> permet de supprimer tous
      les paramètres spécifiques de cette base. <code class="literal">SET FROM
      CURRENT</code> sauvegarde la valeur actuelle du paramètre en tant que
      valeur spécifique de la base.
     </p><p>
      Voir <a class="xref" href="sql-set.html" title="SET"><span class="refentrytitle">SET</span></a> et <a class="xref" href="runtime-config.html" title="Chapitre 19. Configuration du serveur">Chapitre 19</a> pour
      plus d'informations sur les noms de paramètres et valeurs autorisées.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.7.7" }

<div class="pgContent"><p>
   Il est possible de lier une valeur de session par défaut à un rôle plutôt
   qu'à une base. Voir <a class="xref" href="sql-alterrole.html" title="ALTER ROLE"><span class="refentrytitle">ALTER ROLE</span></a> à ce propos. En cas de
   conflit, les configurations spécifiques au rôle l'emportent sur celles
   spécifiques à la base.
  </p></div>

## Exemples { id="id-1.9.3.7.8" }

<div class="pgContent"><p>
   Désactiver les parcours d'index par défaut de la base
   <code class="literal">test</code> ::

   </p></div>

```sql
ALTER DATABASE test SET enable_indexscan TO off;
   
```

<div class="pgContent"><p>
  </p></div>

## Compatibilité { id="id-1.9.3.7.9" }

<div class="pgContent"><p>
   La commande <code class="command">ALTER DATABASE</code> est une extension
   <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="id-1.9.3.7.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createdatabase.html" title="CREATE DATABASE"><span class="refentrytitle">CREATE DATABASE</span></a>, <a class="xref" href="sql-dropdatabase.html" title="DROP DATABASE"><span class="refentrytitle">DROP DATABASE</span></a>, <a class="xref" href="sql-set.html" title="SET"><span class="refentrytitle">SET</span></a>, <a class="xref" href="sql-createtablespace.html" title="CREATE TABLESPACE"><span class="refentrytitle">CREATE TABLESPACE</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-alterconversion.html" title="ALTER CONVERSION"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER CONVERSION</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/sql-alterdatabase.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-alterdefaultprivileges.html" title="ALTER DEFAULT PRIVILEGES">ALTER DEFAULT PRIVILEGES <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/sql-alterdatabase.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/alter_database.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
