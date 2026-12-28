---
title: "19.13. Compatibilité de version et de plateforme"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="runtime-config.html">Configuration du serveur</a></span> » <span class="breadcrumb-node">Compatibilité de version et de plateforme</span><div class="supported-versions">Supported Versions: <a href="../18/runtime-config-compatible.html">18</a> / <strong>17</strong> / <a href="../16/runtime-config-compatible.html">16</a> / <a href="../15/runtime-config-compatible.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="runtime-config-locks.html" title="19.12. Gestion des verrous"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 19.12. Gestion des verrous</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="runtime-config.html" title="Chapitre 19. Configuration du serveur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/runtime-config-compatible.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="runtime-config-error-handling.html" title="19.14. Gestion des erreurs">19.14. Gestion des erreurs <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 19\.13\. Compatibilité de version et de plateforme { id="RUNTIME-CONFIG-COMPATIBLE" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="runtime-config-compatible.html#RUNTIME-CONFIG-COMPATIBLE-VERSION">19.13.1. Versions précédentes de PostgreSQL</a></span></dt><dt><span class="sect2"><a href="runtime-config-compatible.html#RUNTIME-CONFIG-COMPATIBLE-CLIENTS">19.13.2. Compatibilité entre la plateforme et le client</a></span></dt></dl></div></div>

### 19\.13\.1\. Versions précédentes de PostgreSQL { id="RUNTIME-CONFIG-COMPATIBLE-VERSION" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt id="GUC-ARRAY-NULLS"><span class="term"><code class="varname">array_nulls</code> (<code class="type">boolean</code>)</span> <a href="#GUC-ARRAY-NULLS" class="id_link">#</a></dt><dd><a id="id-1.6.6.16.2.2.1.2.1" class="indexterm"></a><p>
        Contrôle si l'analyseur de saisie de tableau reconnaît
        <code class="literal">NULL</code> non-encadré par des guillemets comme élément de tableaux
        NULL. Activé par défaut (<code class="literal">on</code>), il autorise la saisie
        de valeurs NULL dans un tableau. Néanmoins, les versions de
        <span class="productname">PostgreSQL</span> antérieures à la 8.2 ne
        supportent pas les valeurs NULL dans les tableaux. De ce fait, ces versions
        traitent <code class="literal">NULL</code> comme une
        chaîne dont le contenu est <span class="quote">« <span class="quote">NULL</span> »</span>. Pour une compatibilité
        ascendante avec les applications nécessitant l'ancien comportement, ce
        paramètre peut être désactivé (<code class="literal">off</code>).
       </p><p>
        Il est possible de créer des valeurs de tableau contenant des
        valeurs NULL même quand cette variable est à <code class="literal">off</code>.
       </p></dd><dt id="GUC-BACKSLASH-QUOTE"><span class="term"><code class="varname">backslash_quote</code> (<code class="type">enum</code>)</span> <a href="#GUC-BACKSLASH-QUOTE" class="id_link">#</a></dt><dd><a id="id-1.6.6.16.2.2.2.2.1" class="indexterm"></a><a id="id-1.6.6.16.2.2.2.2.2" class="indexterm"></a><p>
        Contrôle si un guillemet simple peut être représenté par un
        <code class="literal">\'</code> dans une chaîne. Il est préférable, et conforme au standard
        SQL, de représenter un guillemet simple en le doublant (<code class="literal">''</code>) mais,
        historiquement, <span class="productname">PostgreSQL</span> a aussi
        accepté <code class="literal">\'</code>. Néanmoins, l'utilisation de
        <code class="literal">\'</code> présente des problèmes de sécurité car
        certains encodages client contiennent des caractères multi-octets
        dans lesquels le dernier octet est l'équivalent ASCII numérique d'un
        <code class="literal">\</code>. Si le code côté
        client ne fait pas un échappement correct, alors une attaque par injection
        SQL est possible. Ce risque peut être évité en s'assurant que le
        serveur rejette les requêtes dans lesquelles apparaît un guillemet
        échappé avec un antislash. Les valeurs autorisées de
        <code class="varname">backslash_quote</code> sont
        <code class="literal">on</code> (autorise <code class="literal">\'</code> en permanence),
        <code class="literal">off</code> (le rejette en permanence) et
        <code class="literal">safe_encoding</code> (ne l'autorise que si l'encodage client
        n'autorise pas l'ASCII <code class="literal">\</code> dans un caractère multioctet).
        <code class="literal">safe_encoding</code> est le paramétrage par défaut.
       </p><p>
        Dans une chaîne littérale conforme au standard,
        <code class="literal">\</code> ne signifie que <code class="literal">\</code>. Ce paramètre
        affecte seulement la gestion des chaînes non conformes, incluant la syntaxe de chaînes
        d'échappement (<code class="literal">E'...'</code>).
       </p></dd><dt id="GUC-ESCAPE-STRING-WARNING"><span class="term"><code class="varname">escape_string_warning</code> (<code class="type">boolean</code>)</span> <a href="#GUC-ESCAPE-STRING-WARNING" class="id_link">#</a></dt><dd><a id="id-1.6.6.16.2.2.3.2.1" class="indexterm"></a><a id="id-1.6.6.16.2.2.3.2.2" class="indexterm"></a><p>
        S'il est activé (<code class="literal">on</code>), un message d'avertissement est
        affiché lorsqu'un antislash (<code class="literal">\</code>) apparaît dans une
        chaîne littérale ordinaire (syntaxe
        <code class="literal">'...'</code>) et que <code class="varname">standard_conforming_strings</code>
        est désactivé. Il est activé par défaut (<code class="literal">on</code>).
       </p><p>
        Les applications qui souhaitent utiliser l'antislash comme
        échappement doivent être modifiées pour utiliser la syntaxe de
        chaîne d'échappement (<code class="literal">E'...'</code>) car le
        comportement par défaut des chaînes ordinaires est maintenant de
        traiter les antislashs comme un caractère ordinaire, d'après le
        standard SQL. Cette variable peut être activée pour aider à
        localiser le code qui doit être changé
       </p></dd><dt id="GUC-REGEX-FLAVOR"><span class="term"><code class="varname">regex_flavor</code> (<code class="type">enum</code>)</span> <a href="#GUC-REGEX-FLAVOR" class="id_link">#</a></dt><dd><a id="id-1.6.6.16.2.2.4.2.1" class="indexterm"></a><a id="id-1.6.6.16.2.2.4.2.2" class="indexterm"></a><p>
        La <span class="quote">« <span class="quote">flaveur</span> »</span> des expressions rationnelles peut être configurée à
        <code class="literal">advanced</code> (avancée), <code class="literal">extended</code>
        (étendue) ou <code class="literal">basic</code> (basique). La valeur par défaut est
        <code class="literal">advanced</code>. La configuration <code class="literal">extended</code>
        peut être utile pour une compatibilité ascendante avec les versions
        antérieures à <span class="productname">PostgreSQL</span> 7.4.
        Voir <a class="xref" href="functions-matching.html#POSIX-SYNTAX-DETAILS" title="9.7.3.1. Détails sur les expressions rationnelles">Section 9.7.3.1</a> pour plus de détails.
       </p></dd><dt id="GUC-LO-COMPAT-PRIVILEGES"><span class="term"><code class="varname">lo_compat_privileges</code> (<code class="type">boolean</code>)</span> <a href="#GUC-LO-COMPAT-PRIVILEGES" class="id_link">#</a></dt><dd><a id="id-1.6.6.16.2.2.5.2.1" class="indexterm"></a><p>
        Dans les versions antérieures à la 9.0, les « Large Objects »
        n'avaient pas de droits d'accès et étaient, en réalité, toujours
        lisibles et modifiables par tous les utilisateurs. L'activation de cette variable
        désactive les nouvelles vérifications sur les droits, pour améliorer
        la compatibilité avec les versions précédentes. Désactivé par
        défaut, seuls les superutilisateurs et les utilisateurs disposant des droits
        <code class="literal">SET</code> adéquats peuvent modifier ce paramètre.
       </p><p>
        Configurer cette variable ne désactive pas toutes les vérifications de
        sécurité pour les « Large Objects »  --  seulement ceux
        dont le comportement par défaut a changé avec
        <span class="productname">PostgreSQL</span> 9.0.
       </p></dd><dt id="GUC-QUOTE-ALL-IDENTIFIERS"><span class="term"><code class="varname">quote_all_identifiers</code> (<code class="type">boolean</code>)</span> <a href="#GUC-QUOTE-ALL-IDENTIFIERS" class="id_link">#</a></dt><dd><a id="id-1.6.6.16.2.2.6.2.1" class="indexterm"></a><p>
        Quand la base de données génère du SQL, ce paramètre force
        tous les identifiants à être entre guillemets, même s'ils ne sont
        pas (actuellement) des mots-clés. Ceci affectera la sortie de
        la commande <code class="command">EXPLAIN</code> ainsi que le résultat
        des fonctions comme <code class="function">pg_get_viewdef</code>. Voir
        aussi l'option <code class="option">--quote-all-identifiers</code> de
        <a class="xref" href="app-pgdump.html" title="pg_dump"><span class="refentrytitle"><span class="application">pg_dump</span></span></a> et <a class="xref" href="app-pg-dumpall.html" title="pg_dumpall"><span class="refentrytitle"><span class="application">pg_dumpall</span></span></a>.
       </p></dd><dt id="GUC-STANDARD-CONFORMING-STRINGS"><span class="term"><code class="varname">standard_conforming_strings</code> (<code class="type">boolean</code>)</span> <a href="#GUC-STANDARD-CONFORMING-STRINGS" class="id_link">#</a></dt><dd><a id="id-1.6.6.16.2.2.7.2.1" class="indexterm"></a><a id="id-1.6.6.16.2.2.7.2.2" class="indexterm"></a><p>
        Contrôle si les chaînes ordinaires (<code class="literal">'...'</code>)
        traitent les antislashs littéralement, comme cela est indiqué
        dans le standard SQL. À partir de
        <span class="productname">PostgreSQL</span> 9.1, ce paramètre est
        activé par défaut, donc à <code class="literal">on</code> (les versions
        précédentes avaient <code class="literal">off</code> par défaut). Les
	applications peuvent vérifier ce paramètre pour déterminer la façon dont
	elles doivent traiter les chaînes littérales. La présence de ce
	paramètre indique aussi que la syntaxe de chaîne d'échappement
	(<code class="literal">E'...'</code>) est supportée. La syntaxe de chaîne d'échappement
	 (<a class="xref" href="sql-syntax-lexical.html#SQL-SYNTAX-STRINGS-ESCAPE" title="4.1.2.2. Constantes chaîne avec des échappements de style C">Section 4.1.2.2</a>)
	doit être utilisée pour les applications traitant les
	antislashs comme des caractères d'échappement.
       </p></dd><dt id="GUC-SYNCHRONIZE-SEQSCANS"><span class="term"><code class="varname">synchronize_seqscans</code> (<code class="type">boolean</code>)</span> <a href="#GUC-SYNCHRONIZE-SEQSCANS" class="id_link">#</a></dt><dd><a id="id-1.6.6.16.2.2.8.2.1" class="indexterm"></a><p>
        Cette variable permet la synchronisation des parcours séquentiels de
        grosses tables pour que les parcours concurrents lisent le même bloc
        à peu près au même moment, et donc partagent la charge
        d'entrées/sorties. Quand ce paramètre est activé, un parcours peut
        commencer au milieu de la table, aller jusqu'à la fin, puis
        <span class="quote">« <span class="quote">revenir au début</span> »</span> pour
        récupérer toutes les lignes, ce qui permet de le synchroniser avec
        l'activité de parcours déjà entamés. Il peut en résulter des
        modifications non prévisibles dans l'ordre des lignes renvoyées par
        les requêtes qui n'ont pas de clause <code class="literal">ORDER BY</code>.
        Désactiver ce paramètre assure un comportement identique aux versions
        précédant la 8.3 pour lesquelles un parcours séquentiel commence
        toujours au début de la table. Activé par défaut
        (<code class="literal">on</code>).
       </p></dd></dl></div></div>

### 19\.13\.2\. Compatibilité entre la plateforme et le client { id="RUNTIME-CONFIG-COMPATIBLE-CLIENTS" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt id="GUC-TRANSFORM-NULL-EQUALS"><span class="term"><code class="varname">transform_null_equals</code> (<code class="type">boolean</code>)</span> <a href="#GUC-TRANSFORM-NULL-EQUALS" class="id_link">#</a></dt><dd><a id="id-1.6.6.16.3.2.1.2.1" class="indexterm"></a><a id="id-1.6.6.16.3.2.1.2.2" class="indexterm"></a><p>
        Lorsque ce paramètre est activé (<code class="literal">on</code>), les expressions de la forme
        <code class="literal"><em class="replaceable"><code>expr</code></em> = NULL</code>
        (ou <code class="literal">NULL = <em class="replaceable"><code>expr</code></em></code>) sont traitées comme
        <code class="literal"><em class="replaceable"><code>expr</code></em> IS NULL</code>, c'est-à-dire qu'elles
        renvoient vrai si <em class="replaceable"><code>expr</code></em> s'évalue à la valeur NULL, et
        faux sinon. Le bon comportement, compatible avec le standard SQL, de
        <code class="literal"><em class="replaceable"><code>expr</code></em> = NULL</code> est de toujours renvoyer
        NULL (inconnu). De ce fait, ce paramètre est désactivé par défaut.
       </p><p>
        Toutefois, les formulaires filtrés dans <span class="productname">Microsoft
         Access</span> engendrent des requêtes qui utilisent
        <code class="literal"><em class="replaceable"><code>expr</code></em> = NULL</code> pour tester les valeurs
        NULL. Il peut donc être souhaitable, lorsque cette intarface est
        utilisée pour accéder à une base de données, d'activer ce paramètre. Comme les
        expressions de la forme <code class="literal"><em class="replaceable"><code>expr</code></em> = NULL</code>
        renvoient toujours la valeur NULL (en utilisant l'interprétation du
        standard SQL), elles ne sont pas très utiles et n'apparaissent pas
        souvent dans les applications normales. De ce fait, ce paramètre a peu
        d'utilité en pratique. Mais la sémantique des expressions impliquant
        des valeurs NULL est souvent source de confusion pour les nouveaux
        utilisateurs. C'est pourquoi ce paramètre n'est pas activé par défaut.
       </p><p>
        Ce paramètre n'affecte que la forme exacte
        <code class="literal">= NULL</code>, pas les autres opérateurs de comparaison ou
        expressions équivalentes en terme de calcul à des expressions
        qui impliquent l'opérateur égal (tels que <code class="literal">IN</code>). De
        ce fait, ce paramètre ne doit pas être considéré comme un correctif général
        à une mauvaise programmation.
       </p><p>
        De plus amples informations sont disponibles dans la
        <a class="xref" href="functions-comparison.html" title="9.2. Fonctions et opérateurs de comparaison">Section 9.2</a>.
       </p></dd><dt id="GUC-ALLOW-ALTER-SYSTEM"><span class="term"><code class="varname">allow_alter_system</code> (<code class="type">boolean</code>)
      <a id="id-1.6.6.16.3.2.2.1.3" class="indexterm"></a>
      </span> <a href="#GUC-ALLOW-ALTER-SYSTEM" class="id_link">#</a></dt><dd><p>
        Quand <code class="literal">allow_alter_system</code> est configuré à
        <code class="literal">off</code>, une erreur est renvoyée si la commande
        <code class="command">ALTER SYSTEM</code> est exécutée. Ce paramètre peut seulement
        être configuré dans le fichier <code class="filename">postgresql.conf</code> ou
        sur la ligne de commande du serveur. La valeur par défaut est
        <code class="literal">on</code>.
       </p><p>
        Notez que cette configuration ne doit pas être vue comme une
        fonctionnalité pour la sécurité. Elle désactive uniquement la commande
        <code class="literal">ALTER SYSTEM</code>. Elle n'empêche pas un superutilisateur
        de modifier la configuration en utilisant d'autres commandes SQL. Un
        superutilisateur a de nombreux moyens pour exécuter des commandes shell
        au niveau du système d'exploitation, et peut de ce fait modifier
        <code class="literal">postgresql.auto.conf</code> quelque soit la valeur de ce
        paramètre.
       </p><p>
        Configurer ce paramètre à off est utile dans les cas où la
        configuration de <span class="productname">PostgreSQL</span> est gérée par un
        outil externe. Dans de tels environnements, un superutilisateur bien
        intentionné pourrait utiliser <span class="emphasis"><em>par erreur</em></span> la commande
        <code class="command">ALTER SYSTEM</code> pour modifier la configuration au lieu
        de passer par l'outil externe. Il pourrait en résulter un comportement
        inattendu, comme l'outil externe qui écrase la modification un peu plus
        tard quand il met à jour la configuration. Configurer ce paramètre à
        <code class="literal">off</code> peut aider à éviter de telles erreurs.
       </p><p>
        Ce paramètre contrôle uniquement l'utilisation de la commande
        <code class="command">ALTER SYSTEM</code>. Les paramètres enregistrés dans
        <code class="filename">postgresql.auto.conf</code> prennent effet même si
        <code class="literal">allow_alter_system</code> est configuré à
        <code class="literal">off</code>.
       </p></dd></dl></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="runtime-config-locks.html" title="19.12. Gestion des verrous"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 19.12. Gestion des verrous</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="runtime-config.html" title="Chapitre 19. Configuration du serveur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/runtime-config-compatible.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="runtime-config-error-handling.html" title="19.14. Gestion des erreurs">19.14. Gestion des erreurs <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/runtime-config-compatible.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/config.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
