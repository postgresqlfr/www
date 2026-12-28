---
title: "CREATE DATABASE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE DATABASE</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/sql-createdatabase.html">17</a> / <a href="../16/sql-createdatabase.html">16</a> / <a href="../15/sql-createdatabase.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-createconversion.html" title="CREATE CONVERSION"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE CONVERSION</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/sql-createdatabase.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createdomain.html" title="CREATE DOMAIN">CREATE DOMAIN <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-CREATEDATABASE"></a><div class="titlepage"></div><a id="id-1.9.3.61.1" class="indexterm"></a></div>

## <span class="refentrytitle">CREATE DATABASE</span>

<div class="pgContent"><p>CREATE DATABASE — Créer une nouvelle base de données</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">CREATE DATABASE <em class="replaceable"><code>nom</code></em>
    [ WITH ] [ OWNER [=] <em class="replaceable"><code>nom_utilisateur</code></em> ]
             [ TEMPLATE [=] <em class="replaceable"><code>modèle</code></em> ]
             [ ENCODING [=] <em class="replaceable"><code>codage</code></em> ]
             [ STRATEGY [=] <em class="replaceable"><code>stratégie</code></em> ]
             [ LOCALE [=] <em class="replaceable"><code>locale</code></em> ]
             [ LC_COLLATE [=] <em class="replaceable"><code>lc_collate</code></em> ]
             [ LC_CTYPE [=] <em class="replaceable"><code>lc_ctype</code></em> ]
             [ BUILTIN_LOCALE [=] <em class="replaceable"><code>locale_native</code></em> ]
             [ ICU_LOCALE [=] <em class="replaceable"><code>locale_icu</code></em> ]
             [ ICU_RULES [=] <em class="replaceable"><code>regles_icu</code></em> ]
             [ LOCALE_PROVIDER [=] <em class="replaceable"><code>fournisseur_locale</code></em> ]
             [ COLLATION_VERSION = <em class="replaceable"><code>version_collation</code></em> ]
             [ TABLESPACE [=] <em class="replaceable"><code>tablespace</code></em> ]
             [ ALLOW_CONNECTIONS [=] <em class="replaceable"><code>connexion_autorisee</code></em> ]
             [ CONNECTION LIMIT [=] <em class="replaceable"><code>limite_connexion</code></em> ]
             [ IS_TEMPLATE [=] <em class="replaceable"><code>est_template</code></em> ] ]
             [ OID [=] <em class="replaceable"><code>oid</code></em> ]
  </pre></div>

## Description { id="id-1.9.3.61.5" }

<div class="pgContent"><p>
   <code class="command">CREATE DATABASE</code> crée une nouvelle
   base de données.
  </p><p>
   Pour créer une base de données, il faut être superutilisateur
   ou avoir le droit spécial <code class="literal">CREATEDB</code>.
   Voir à ce sujet <a class="xref" href="sql-createuser.html" title="CREATE USER"><span class="refentrytitle">CREATE USER</span></a>.
  </p><p>
   Par défaut, la nouvelle base de données est créée en clonant la base
   système standard <code class="literal">template1</code>.  Un modèle différent peut
   être utilisé en écrivant <code class="literal">TEMPLATE <em class="replaceable"><code>nom</code></em></code>.  En particulier, la clause
   <code class="literal">TEMPLATE template0</code> permet de créer une base de données
   vierge (une base où aucun objet défini par un utilisateur n'existe et où
   les objets système n'ont pas été modifiés) qui ne contient que les objets
   standards pré-définis dans la version de
   <span class="productname">PostgreSQL</span> utilisée. C'est utile pour ne pas
   copier les objets locaux ajoutés à <code class="literal">template1</code>.
  </p></div>

## Paramètres { id="id-1.9.3.61.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt id="CREATE-DATABASE-NAME"><span class="term"><em class="replaceable"><code>nom</code></em></span> <a href="#CREATE-DATABASE-NAME" class="id_link">#</a></dt><dd><p>
      Le nom de la base de données à créer.
     </p></dd><dt id="CREATE-DATABASE-USER-NAME"><span class="term"><em class="replaceable"><code>nom_utilisateur</code></em></span> <a href="#CREATE-DATABASE-USER-NAME" class="id_link">#</a></dt><dd><p>
      Le nom de l'utilisateur propriétaire de la nouvelle base de données ou
      <code class="literal">DEFAULT</code> pour l'option par défaut (c'est-à-dire le
      nom de l'utilisateur qui exécute la commande). Pour créer une base de
      données dont le propriétaire est un autre rôle, vous devez être capable
      d'exécuter <code class="literal">SET ROLE</code> vers ce rôle.
     </p></dd><dt id="CREATE-DATABASE-TEMPLATE"><span class="term"><em class="replaceable"><code>modèle</code></em></span> <a href="#CREATE-DATABASE-TEMPLATE" class="id_link">#</a></dt><dd><p>
      Le nom du modèle squelette de la nouvelle base de données ou
      <code class="literal">DEFAULT</code> pour le modèle par défaut
      (<code class="literal">template1</code>).
     </p></dd><dt id="CREATE-DATABASE-ENCODING"><span class="term"><em class="replaceable"><code>encodage</code></em></span> <a href="#CREATE-DATABASE-ENCODING" class="id_link">#</a></dt><dd><p>
      Le jeu de caractères de la nouvelle base de données.
      Peut-être une chaîne (par exemple <code class="literal">'SQL_ASCII'</code>), un
      nombre de jeu de caractères de type entier ou <code class="literal">DEFAULT</code>
      pour le jeu de caractères par défaut (en fait, celui de la base
      modèle).
      Les jeux de caractères supportés par le serveur
      <span class="productname">PostgreSQL</span> sont décrits dans
      <a class="xref" href="multibyte.html#MULTIBYTE-CHARSET-SUPPORTED" title="23.3.1. Jeux de caractères supportés">Section 23.3.1</a>.
      Voir ci-dessous pour des restrictions supplémentaires.
     </p></dd><dt id="CREATE-DATABASE-STRATEGY"><span class="term"><em class="replaceable"><code>stratégie</code></em></span> <a href="#CREATE-DATABASE-STRATEGY" class="id_link">#</a></dt><dd><p>
      Stratégie à utiliser pour la création d'un nouvelle base de données.  Si
      la stratégie <code class="literal">WAL_LOG</code> est utilisée, la base sera copiée
      bloc par bloc et chaque bloc sera écrit séparément dans les journaux de
      transactions. C'est la stratégie la plus efficace dans le cas où la base
      est petit et, de ce fait, c'est la stratégie par défaut.  La stratégie
      plus ancienne, <code class="literal">FILE_COPY</code>, est aussi disponible. Cette
      stratégie écrit un petit enregistrement dans le journal pour chaque
      tablespace utilisé par la base de données cible. Chaque enregistrement
      représente la copie d'un répertoire entier vers un nouvel emplacement au
      niveau du système de fichiers. Bien que cela réduise fortement le volume
      des journaux de transactions, tout spécialement si la base modèle est
      volumineuse, cela force aussi le système à exécuter un checkpoint avant et
      après la création de la nouvelle base. Dans certaines situations, ceci
      pourrait avoir un impact négatif visible sur les performances globales du
      système.
      La stratégie <code class="literal">FILE_COPY</code> est affectée par le paramètre
      <a class="xref" href="runtime-config-resource.html#GUC-FILE-COPY-METHOD">file_copy_method</a>.
     </p></dd><dt id="CREATE-DATABASE-LOCALE"><span class="term"><em class="replaceable"><code>locale</code></em></span> <a href="#CREATE-DATABASE-LOCALE" class="id_link">#</a></dt><dd><p>
        Configure la tri de collation et la classification des caractères par
        défaut dans la nouvelle base de données. La collation affecte l'ordre
        de tri appliqué aux chaînes, par exemple dans les requêtes avec
        <code class="literal">ORDER BY</code>, ainsi que l'ordre utilisé dans les index
        pour les colonnes de texte. La classification des caractères affecte
        la catégorisation des caractères, par exemple minuscule, majuscule et
        chiffre. De plus, configure les aspects associés de l'environnement du
        système d'exploitation,
        <code class="literal">LC_COLLATE</code> et <code class="literal">LC_CTYPE</code>. La
        valeur par défaut correspond au paramétrage de la base de données
        modèle. Voir <a class="xref" href="collation.html#COLLATION-MANAGING-CREATE-LIBC" title="23.2.2.3.1. Collations libc">Section 23.2.2.3.1</a> et <a class="xref" href="collation.html#COLLATION-MANAGING-CREATE-ICU" title="23.2.2.3.2. Collations ICU">Section 23.2.2.3.2</a> pour les détails.
       </p><p>
        Peut être surchargé en configurant individuellement <a class="xref" href="sql-createdatabase.html#CREATE-DATABASE-LC-COLLATE"><em class="replaceable"><code>lc_collate</code></em></a>, <a class="xref" href="sql-createdatabase.html#CREATE-DATABASE-LC-CTYPE"><em class="replaceable"><code>lc_ctype</code></em></a>, <a class="xref" href="sql-createdatabase.html#CREATE-DATABASE-BUILTIN-LOCALE"><em class="replaceable"><code>builtin_locale</code></em></a> ou <a class="xref" href="sql-createdatabase.html#CREATE-DATABASE-ICU-LOCALE"><em class="replaceable"><code>locale_icu</code></em></a>.
     </p><p>
      Si <a class="xref" href="sql-createdatabase.html#CREATE-DATABASE-LOCALE-PROVIDER"><em class="replaceable"><code>fournisseur_locale</code></em></a> vaut
      <code class="literal">builtin</code>, alors <em class="replaceable"><code>locale</code></em> ou
      <em class="replaceable"><code>builtin_locale</code></em> doit être indiqué et
      configuré à <code class="literal">C</code>, à <code class="literal">C.UTF-8</code> ou à
      <code class="literal">PG_UNICODE_FAST</code>.
     </p><div class="tip"><h3 class="title">Astuce</h3><p>
       Les autres paramètres de locales, à savoir <a class="xref" href="runtime-config-client.html#GUC-LC-MESSAGES">lc_messages</a>, <a class="xref" href="runtime-config-client.html#GUC-LC-MONETARY">lc_monetary</a>, <a class="xref" href="runtime-config-client.html#GUC-LC-NUMERIC">lc_numeric</a> et <a class="xref" href="runtime-config-client.html#GUC-LC-TIME">lc_time</a>, ne sont
       pas fixés par base de données et ne sont donc pas configurés par cette
       commande. Si vous voulez le faire pour une base spécifique, vous pouvez
       utiliser <code class="literal">ALTER DATABASE ... SET</code>.
      </p></div></dd><dt id="CREATE-DATABASE-LC-COLLATE"><span class="term"><em class="replaceable"><code>lc_collate</code></em></span> <a href="#CREATE-DATABASE-LC-COLLATE" class="id_link">#</a></dt><dd><p>
      Configure <code class="literal">LC_COLLATE</code> dans l'environnement du système
      d'exploitation du serveur. La valeur par défaut est la configuration de
      <a class="xref" href="sql-createdatabase.html#CREATE-DATABASE-LOCALE"><em class="replaceable"><code>locale</code></em></a> si indiqué. Sinon, la configuration
      est identique à la base modèle. Voir ci-dessous pour les restrictions
      supplémentaires..
     </p><p>
      Si <a class="xref" href="sql-createdatabase.html#CREATE-DATABASE-LOCALE-PROVIDER"><em class="replaceable"><code>fournisseur_locale</code></em></a> vaut
      <code class="literal">libc</code>, alors configure l'ordre de collation par défaut
      à utiliser dans la nouvelle base de données, surchargeant ainsi la
      configuration de <a class="xref" href="sql-createdatabase.html#CREATE-DATABASE-LOCALE"><em class="replaceable"><code>locale</code></em></a>.
     </p></dd><dt id="CREATE-DATABASE-LC-CTYPE"><span class="term"><em class="replaceable"><code>lc_ctype</code></em></span> <a href="#CREATE-DATABASE-LC-CTYPE" class="id_link">#</a></dt><dd><p>
      Configure <code class="literal">LC_CTYPE</code> dans l'environnement du système
      d'exploitation du serveur. La valeur par défaut est la configuration de
      <a class="xref" href="sql-createdatabase.html#CREATE-DATABASE-LOCALE"><em class="replaceable"><code>locale</code></em></a> si indiqué. Sinon, la configuration
      est identique à la base modèle. Voir ci-dessous pour les restrictions
      supplémentaires.
     </p><p>
      Si <a class="xref" href="sql-createdatabase.html#CREATE-DATABASE-LOCALE-PROVIDER"><em class="replaceable"><code>fournisseur_locale</code></em></a> vaut
      <code class="literal">libc</code>, alors configure la classification des caractères
      par défaut à utiliser dans la nouvelle base de données, surchargeant ainsi
      la configuration de <a class="xref" href="sql-createdatabase.html#CREATE-DATABASE-LOCALE"><em class="replaceable"><code>locale</code></em></a>.
     </p></dd><dt id="CREATE-DATABASE-BUILTIN-LOCALE"><span class="term"><em class="replaceable"><code>builtin_locale</code></em></span> <a href="#CREATE-DATABASE-BUILTIN-LOCALE" class="id_link">#</a></dt><dd><p>
      Indique la locale du fournisseur natif pour la classification d'ordre et
      de caractères par défaut de la base de données, surchargeant la
      configuration <a class="xref" href="sql-createdatabase.html#CREATE-DATABASE-LOCALE"><em class="replaceable"><code>locale</code></em></a>.  Le <a class="link" href="sql-createdatabase.html#CREATE-DATABASE-LOCALE-PROVIDER">fournisseur de locale</a>
      doit être <code class="literal">builtin</code>. La valeur par défaut correspond à
      la valeur de <a class="xref" href="sql-createdatabase.html#CREATE-DATABASE-LOCALE"><em class="replaceable"><code>locale</code></em></a> si indiqué ;
      sinon, c'est la même configuration que celle de la base modèle.
     </p><p>
      Les locales disponibles pour le fournisseur <code class="literal">builtin</code>
      sont <code class="literal">C</code>, <code class="literal">C.UTF-8</code> et
      <code class="literal">PG_UNICODE_FAST</code>.
     </p></dd><dt id="CREATE-DATABASE-ICU-LOCALE"><span class="term"><em class="replaceable"><code>locale_icu</code></em></span> <a href="#CREATE-DATABASE-ICU-LOCALE" class="id_link">#</a></dt><dd><p>
      Indique la locale ICU (voir <a class="xref" href="collation.html#COLLATION-MANAGING-CREATE-ICU" title="23.2.2.3.2. Collations ICU">Section 23.2.2.3.2</a>) pour le tri de collation
      et la classification des caractères par défaut, surchargeant la
      configuration de <a class="xref" href="sql-createdatabase.html#CREATE-DATABASE-LOCALE"><em class="replaceable"><code>locale</code></em></a>.  le <a class="link" href="sql-createdatabase.html#CREATE-DATABASE-LOCALE-PROVIDER">fournisseur de locale</a>
      doit être ICU. La valeur par défaut correspond à la configuration de
      <a class="xref" href="sql-createdatabase.html#CREATE-DATABASE-LOCALE"><em class="replaceable"><code>locale</code></em></a> si indiquée ; sinon
      même configuration que la base de données modèle.
     </p></dd><dt id="CREATE-DATABASE-ICU-RULES"><span class="term"><em class="replaceable"><code>règles_icu</code></em></span> <a href="#CREATE-DATABASE-ICU-RULES" class="id_link">#</a></dt><dd><p>
      Indique les règles de collation supplémentaires pour personnaliser le
      comportement de la collation par défaut de cette base de données. Ceci
      est accepté uniquement par ICU. Voir <a class="xref" href="collation.html#ICU-TAILORING-RULES" title="23.2.3.4. Règles d'adaptation ICU">Section 23.2.3.4</a>
      pour des détails.
     </p></dd><dt id="CREATE-DATABASE-LOCALE-PROVIDER"><span class="term"><em class="replaceable"><code>fournisseur_locale</code></em></span> <a href="#CREATE-DATABASE-LOCALE-PROVIDER" class="id_link">#</a></dt><dd><p>
      Indique le fournisseur à utiliser pour la collation par défaut dans cette
      base. Les valeurs possibles sont : <code class="literal">builtin</code>,
      <code class="literal">icu</code><a id="id-1.9.3.61.6.2.12.2.1.3" class="indexterm"></a>
      (si le serveur a été compilé avec le support d'ICU) ou <code class="literal">libc</code>.
      Par défaut, le fournisseur est identique à celui de <a class="xref" href="sql-createdatabase.html#CREATE-DATABASE-TEMPLATE"><em class="replaceable"><code>modèle</code></em></a>. Voir <a class="xref" href="locale.html#LOCALE-PROVIDERS" title="23.1.4. Fournisseurs de locale">Section 23.1.4</a> pour les détails.
     </p></dd><dt id="CREATE-DATABASE-COLLATION-VERSION"><span class="term"><em class="replaceable"><code>version_collation</code></em></span> <a href="#CREATE-DATABASE-COLLATION-VERSION" class="id_link">#</a></dt><dd><p>
      Indique la chaîne de version de la collation à enregistrer dans la base.
      Normalement, ceci devrait être omis, ce qui fera que la version sera
      calculée à partir de la version actuelle de la collation de la base, telle
      qu'elle était fournie par le système d'exploitation. Cette option a pour
      but d'être utilisée par <code class="command">pg_upgrade</code> en codant la version
      d'une installation existante.
     </p><p>
      Voir aussi <a class="xref" href="sql-alterdatabase.html" title="ALTER DATABASE"><span class="refentrytitle">ALTER DATABASE</span></a> pour savoir comment
      gérer les différences de version dans la collation.
     </p></dd><dt id="CREATE-DATABASE-TABLESPACE-NAME"><span class="term"><em class="replaceable"><code>tablespace</code></em></span> <a href="#CREATE-DATABASE-TABLESPACE-NAME" class="id_link">#</a></dt><dd><p>
      Le nom du tablespace associé à la nouvelle base de
      données ou <code class="literal">DEFAULT</code> pour le tablespace de
      la base de données modèle. Ce tablespace est celui par
      défaut pour les objets créés dans cette base de données. Voir
      <a class="xref" href="sql-createtablespace.html" title="CREATE TABLESPACE"><span class="refentrytitle">CREATE TABLESPACE</span></a>
      pour plus d'informations.
     </p></dd><dt id="CREATE-DATABASE-ALLOWCONN"><span class="term"><em class="replaceable"><code>allowconn</code></em></span> <a href="#CREATE-DATABASE-ALLOWCONN" class="id_link">#</a></dt><dd><p>
      À false, personne ne peut se connecter à cette base de données. La
      valeur par défaut est true, ce qui permet les connexions (sauf
      restriction par d'autres mécanismes, comme
      <code class="literal">GRANT</code>/<code class="literal">REVOKE CONNECT</code>).
     </p></dd><dt id="CREATE-DATABASE-CONNLIMIT"><span class="term"><em class="replaceable"><code>limite_connexion</code></em></span> <a href="#CREATE-DATABASE-CONNLIMIT" class="id_link">#</a></dt><dd><p>
      Le nombre de connexions concurrentes à la base
      de données. -1 (valeur par défaut) signifie qu'il n'y a pas de
      limite.
     </p></dd><dt id="CREATE-DATABASE-ISTEMPLATE"><span class="term"><em class="replaceable"><code>istemplate</code></em></span> <a href="#CREATE-DATABASE-ISTEMPLATE" class="id_link">#</a></dt><dd><p>
      À true, cette base de données peut être clonée par tout utilisateur
      ayant l'attribut <code class="literal">CREATEDB</code> ; à false, seuls les
      superutilisateurs ou le propriétaire de la base de données peuvent la
      cloner.
     </p></dd><dt id="CREATE-DATABASE-OID"><span class="term"><em class="replaceable"><code>oid</code></em></span> <a href="#CREATE-DATABASE-OID" class="id_link">#</a></dt><dd><p>
      L'identifiant d'objet à utiliser pour la nouvelle base de données. Si ce
      paramètre n'est pas spécifié, <span class="productname">PostgreSQL</span>
      choisira automatiquement un OID convenable. Ce paramètre a principalement
      pour but une utilisation interne par
      <span class="application">pg_upgrade</span>, et seul
      <span class="application">pg_upgrade</span> peut indiquer une valeur inférieure
      à 16384.
     </p></dd></dl></div><p>
   L'ordre des paramètres optionnels n'a aucune importance.
  </p></div>

## Notes { id="id-1.9.3.61.7" }

<div class="pgContent"><p>
   La commande <code class="command">CREATE DATABASE</code> ne peut pas être exécutée à l'intérieur d'un
   bloc de transactions.
  </p><p>
   Les erreurs sur la ligne <span class="quote">« <span class="quote">ne peut initialiser le répertoire de la base de données</span> »</span>
   (<span class="quote">« <span class="quote">could not initialize database directory</span> »</span> dans la version originale) sont le plus
   souvent dues à des droits insuffisants sur le répertoire de données, à
   un disque plein ou à un autre problème relatif au système de fichiers.
  </p><p>
   L'instruction
   <a class="link" href="sql-dropdatabase.html" title="DROP DATABASE"><code class="command">DROP DATABASE</code></a>
   est utilisée pour supprimer la base de données.
  </p><p>
   Le programme <a class="xref" href="app-createdb.html" title="createdb"><span class="refentrytitle"><span class="application">createdb</span></span></a> est
   un enrobage de cette commande fourni par commodité.
  </p><p>
   Les paramètres de configuration au niveau base de données, configurés avec
   <a class="link" href="sql-alterdatabase.html" title="ALTER DATABASE"><code class="command">ALTER DATABASE</code></a>)
   et les droits sur la base (configurés avec <a class="link" href="sql-grant.html" title="GRANT"><code class="command">GRANT</code></a>) ne sont pas copiés à
   partir de la base de données modèle.
  </p><p>
   Bien qu'il soit possible de copier une base de données autre que
   <code class="literal">template1</code> en spécifiant son nom comme modèle, cela n'est pas
   (encore) prévu comme une fonctionnalité
   <span class="quote">« <span class="quote"><code class="command">COPY DATABASE</code></span> »</span> d'usage général.
   La limitation principale est qu'aucune autre session ne peut être connectée
   à la base modèle pendant sa copie. <code class="command">CREATE DATABASE</code>
   échouera s'il y a une autre connexion au moment de son exécution ;
   sinon, les nouveaux connexions à la base modèle seront verrouillées jusqu'à
   la fin de la commande <code class="command">CREATE DATABASE</code>.
   La <a class="xref" href="manage-ag-templatedbs.html" title="22.3. Bases de données modèles">Section 22.3</a> fournit plus d'informations à ce
   sujet.
  </p><p>
   L'encodage du jeu de caractère spécifié pour la nouvelle base de données
   doit être compatible avec les paramètre de locale
   (<code class="literal">LC_COLLATE</code> et <code class="literal">LC_CTYPE</code>).
   Si la locale est <code class="literal">C</code> (ou de la même façon
   <code class="literal">POSIX</code>), alors tous les encodages sont autorisés. Pour
   d'autres paramètres de locale, il n'y a qu'un encodage qui fonctionnera
   correctement. (Néanmoins, sur Windows, l'encodage UTF-8 peut être utilisée
   avec toute locale.) <code class="command">CREATE DATABASE</code>
   autorisera les superutilisateurs à spécifier l'encodage
   <code class="literal">SQL_ASCII</code> quelque soit le paramètre locale mais ce
   choix devient obsolète et peut occasionner un mauvais comportement des
   fonctions sur les chaînes si des données dont l'encodage n'est pas
   compatible avec la locale sont stockées dans la base.
  </p><p>
   Les paramètres d'encodage et de locale doivent correspondre à ceux de la
   base modèle, excepté quand la base template0 est utilisée comme modèle. La
   raison en est que d'autres bases de données pourraient contenir des données
   qui ne correspondent pas à l'encodage indiqué, ou pourraient contenir des
   index dont l'ordre de tri est affecté par <code class="literal">LC_COLLATE</code> et
   <code class="literal">LC_CTYPE</code>. Copier ces données peut résulter en une base de
   données qui est corrompue suivant les nouveaux paramètres.
   <code class="literal">template0</code>, par contre, ne contient aucun index pouvant
   être affecté par ces paramètres.
  </p><p>
   Il n'existe actuellement aucune option pour utiliser une locale de base avec
   des comparaisons non déterministes (voir <a class="link" href="sql-createcollation.html" title="CREATE COLLATION"><code class="command">CREATE COLLATION</code></a> pour
   une explication). Si c'est nécessaire, alors les collations par colonne
   devront être utilisées.
  </p><p>
   L'option <code class="literal">CONNECTION LIMIT</code> n'est qu'approximativement
   contraignante ; si deux nouvelles sessions commencent sensiblement en
   même temps alors qu'un seul <span class="quote">« <span class="quote">connecteur</span> »</span> à la base est
   disponible, il est possible que les deux échouent. De plus, les
   superutilisateurs et les processus worker ne sont pas soumis à cette
   limite.
  </p></div>

## Exemples { id="id-1.9.3.61.8" }

<div class="pgContent"><p>
   Créer une nouvelle base de données :

   </p></div>

```sql
CREATE DATABASE lusiadas;
   
```

<div class="pgContent"><p>
  </p><p>
   Créer une base de données <code class="literal">ventes</code> possédée par l'utilisateur
   <code class="literal">app_ventes</code> utilisant le tablespace <code class="literal">espace_ventes</code>
   comme espace par défaut :

   </p></div>

```sql
CREATE DATABASE ventes OWNER app_ventes TABLESPACE espace_ventes;
   
```

<div class="pgContent"><p>
  </p><p>
   Pour créer une base <code class="literal">music</code> avec une locale différente :
   </p></div>

```sql
CREATE DATABASE music
    LOCALE 'sv_SE.utf8'
    TEMPLATE template0;
   
```

<div class="pgContent"><p>
   Dans cet exemple, la clause <code class="literal">TEMPLATE template0</code> est
   nécessaire si la locale spécifiée est différente de celle de
   <code class="literal">template1</code>.  (Sinon, préciser explicitement la locale est
   redondant.)
  </p><p>
   Pour créer une base <code class="literal">music2</code> avec une locale différente et
   et un jeu de caractère différent :

   </p><pre class="programlisting">+CREATE DATABASE music2
    LOCALE 'sv_SE.iso885915'
    ENCODING LATIN9
    TEMPLATE template0;
   </pre><p>
   La locale et l'encodage spécifiés doivent correspondre, ou une erreur sera
   levée.
  </p><p>
   Veuillez noter que les noms de locale sont spécifiques au système
   d'exploitation, par conséquent la commande précédente pourrait ne pas
   fonctionner de la même façon partout.
  </p></div>

## Compatibilité { id="id-1.9.3.61.9" }

<div class="pgContent"><p>
   Il n'existe pas d'instruction <code class="command">CREATE DATABASE</code>
   dans le standard SQL. Les bases de données sont équivalentes aux
   catalogues, dont la création est définie par l'implantation.
  </p></div>

## Voir aussi { id="id-1.9.3.61.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-alterdatabase.html" title="ALTER DATABASE"><span class="refentrytitle">ALTER DATABASE</span></a>, <a class="xref" href="sql-dropdatabase.html" title="DROP DATABASE"><span class="refentrytitle">DROP DATABASE</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-createconversion.html" title="CREATE CONVERSION"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE CONVERSION</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/sql-createdatabase.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createdomain.html" title="CREATE DOMAIN">CREATE DOMAIN <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/sql-createdatabase.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/create_database.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
