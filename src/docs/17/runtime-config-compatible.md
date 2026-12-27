---
title: "19.13. Compatibilité de version et de plateforme"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="runtime-config.html">Configuration du serveur</a></span> » <span class="breadcrumb-node">Compatibilité de version et de plateforme</span><div class="supported-versions">Supported Versions: <a href="../18/runtime-config-compatible.html">18</a> / <strong>17</strong> / <a href="../16/runtime-config-compatible.html">16</a> / <a href="../15/runtime-config-compatible.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="runtime-config-locks.html" title="19.12. Gestion des verrous">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="runtime-config.html" title="Chapitre 19. Configuration du serveur">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="runtime-config-error-handling.html" title="19.14. Gestion des erreurs">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">19.12. Gestion des verrous </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 19.14. Gestion des erreurs</td></tr></table></div></div>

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
       </p></dd></dl></div></div>
