---
title: "CREATE LANGUAGE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE LANGUAGE</span><div class="supported-versions">Supported Versions: <a href="../18/sql-createlanguage.html">18</a> / <a href="../17/sql-createlanguage.html">17</a> / <a href="../16/sql-createlanguage.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-createindex.html" title="CREATE INDEX"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE INDEX</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/sql-createlanguage.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-creatematerializedview.html" title="CREATE MATERIALIZED VIEW">CREATE MATERIALIZED VIEW <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-CREATELANGUAGE"></a><div class="titlepage"></div><a id="id-1.9.3.70.1" class="indexterm"></a></div>

## <span class="refentrytitle">CREATE LANGUAGE</span>

<div class="pgContent"><p>CREATE LANGUAGE — Définir un nouveau langage procédural</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">CREATE [ OR REPLACE ] [ TRUSTED ] [ PROCEDURAL ] LANGUAGE <em class="replaceable"><code>nom</code></em>
    HANDLER <em class="replaceable"><code>gestionnaire_appel</code></em> [ VALIDATOR <em class="replaceable"><code>fonction_validation</code></em> ]
CREATE [ OR REPLACE ] [ TRUSTED ] [ PROCEDURAL ] LANGUAGE <em class="replaceable"><code>nom</code></em></pre></div>

## Description { id="SQL-CREATELANGUAGE-DESCRIPTION" }

<div class="pgContent"><p>
   <code class="command">CREATE LANGUAGE</code> enregistre un nouveau langage
   procédural à une base de données <span class="productname">PostgreSQL</span>. En
   conséquence, les fonctions et procédures peuvent être
   définies dans ce nouveau langage.
  </p><p>
   <code class="command">CREATE LANGUAGE</code> associe en fait le nom du langage à
   un ou des fonctions de gestion qui sont responsable de l'exécution des fonctions
   écrites dans le langage. <a class="xref" href="xplang.html" title="Chapitre 42. Langages de procédures">Chapitre 42</a> offre de plus amples
   informations sur les gestionnaires de fonctions.
  </p><p>
   <code class="command">CREATE OR REPLACE LANGUAGE</code> va soit créer un nouveau
   langage, soit remplacer une définition existante. Si le langage existe
   déjà, ses paramètres sont mis à jour suivant la commande, mais le
   propriétaire et les droits ne changent pas, et toutes les fonctions
   existantes écrite dans ce langage sont supposées être toujours valides.
  </p><p>
   Un utilisateur doit être un superutilisateur
   <span class="productname">PostgreSQL</span> pour enregistrer un nouveau langage
   ou modifier les paramètres d'un langage existant. Néanmoins, une fois que
   le langage est créé, il est possible d'affecter un propriétaire autre qu'un
   superutilisateur, qui pourrait le supprimer, modifier ses droits, le
   renommer ou lui affecter un autre propriétaire. (Néanmoins, n'affectez pas
   un utilisateur standard comme propriétaire d'une fonction C ; cela
   créerait un moyen d'escalade de droits pour cet utilisateur.
  </p><p>
   La syntaxe de <code class="command">CREATE LANGUAGE</code> qui ne fournit pas de
   fonction de gestion est obsolète. Pour des raisons de compatibilité
   ascendante avec les anciens fichiers de sauvegarde, c'est interprété
   comme un <code class="command">CREATE EXTENSION</code>. Ceci fonctionnera
   si le langage a été préparé sous la forme d'une extension de même
   nom, ce qui est la façon conventionnelle de configurer les langages
   de procédures.
  </p></div>

## Paramètres { id="SQL-CREATELANGUAGE-PARAMETERS" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">TRUSTED</code></span></dt><dd><p>
      <code class="literal">TRUSTED</code> indique que le langage ne donne pas accès
      aux données auquel l'utilisateur n'a pas normalement accès. Si ce mot
      clé est omis à l'enregistrement du langage, seuls les superutilisateurs
      peuvent utiliser ce langage pour créer de nouvelles fonctions.
     </p></dd><dt><span class="term"><code class="literal">PROCEDURAL</code></span></dt><dd><p>
      Sans objet.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom du nouveau langage procédural.
      Il ne peut y avoir deux langages portant le même nom au sein
      de la base de données.
     </p></dd><dt><span class="term"><code class="literal">HANDLER</code> <em class="replaceable"><code>gestionnaire_appel</code></em></span></dt><dd><p>
      <em class="replaceable"><code>gestionnaire_appel</code></em> est le
      nom d'une fonction précédemment enregistrée. C'est elle qui est appelée pour
      exécuter les fonctions du langage procédural. Le gestionnaire d'appels
      d'un langage procédural doit être écrit dans un langage compilé,
      tel que le C, avec la convention d'appel version 1 et enregistré dans
      <span class="productname">PostgreSQL</span> comme une fonction ne prenant aucun
      argument et retournant le type <code class="type">language_handler</code>, type
      servant essentiellement à identifier la fonction comme gestionnaire
      d'appels.
     </p></dd><dt><span class="term"><code class="literal">INLINE</code> <em class="replaceable"><code>gestionnaire_en_ligne</code></em></span></dt><dd><p>
      <em class="replaceable"><code>gestionnaire_en_ligne</code></em> est
      le nom d'une fonction déjà enregistrée qui sera appelée pour exécuter
      un bloc de code anonyme (voir la commande <a class="link" href="sql-do.html" title="DO"><code class="command">DO</code></a>)
      dans ce langage. Si aucune fonction <em class="replaceable"><code>gestionnaire_en_ligne</code></em> n'est indiquée,
      le langage ne supporte pas les blocs de code anonymes. La fonction de
      gestion doit prendre un argument du type <code class="type">internal</code>, qui
      sera la représentation interne de la commande <code class="command">DO</code>, et
      il renverra le type <code class="type">void</code>. La valeur de retour du
      gestionnaire est ignorée.
     </p></dd><dt><span class="term"><code class="literal">VALIDATOR</code> <em class="replaceable"><code>fonction_validation</code></em></span></dt><dd><p>
      <em class="replaceable"><code>fonction_validation</code></em> est le
      nom d'une fonction précédemment enregistrée. C'est elle qui est appelée
      pour valider toute nouvelle fonction écrite dans ce langage.
      Si aucune fonction de validation n'est spécifiée, alors toute
      nouvelle fonction n'est pas vérifiée à sa création. La fonction de
      validation prend obligatoirement un argument de type <code class="type">oid</code>, OID de
      la fonction à créer, et renvoie par convention <code class="type">void</code>.
     </p><p>
      Une fonction de validation contrôle généralement le corps de la
      fonction pour s'assurer de sa justesse syntaxique mais peut également
      vérifier d'autres propriétés de la fonction (l'incapacité du langage
      à gérer certains types d'argument, par exemple). Le signalement d'erreur
      se fait à l'aide de la fonction <code class="function">ereport()</code>.
      La valeur de retour de la fonction est ignorée.
     </p></dd></dl></div></div>

## Notes { id="SQL-CREATELANGUAGE-NOTES" }

<div class="pgContent"><p>
   Utiliser <a class="link" href="sql-droplanguage.html" title="DROP LANGUAGE"><code class="command">DROP LANGUAGE</code></a>
   pour supprimer un langage procédural.
  </p><p>
   Le catalogue système <code class="classname">pg_language</code> (voir
   <a class="xref" href="catalog-pg-language.html" title="53.29. pg_language">Section 53.29</a>) contient des informations sur les langages
   installés. De plus, la commande <span class="application">psql</span> 
   <code class="command">\dL</code> liste les langages installées.
  </p><p>
   Pour créer des fonctions dans un langage procédural, l'utilisateur doit
   posséder le droit <code class="literal">USAGE</code> pour ce langage. Par défaut,
   <code class="literal">USAGE</code> est donné à <code class="literal">PUBLIC</code> (c'est-à-dire tout le monde)
   pour les langages de confiance. Ce droit peut être révoqué si nécessaire.
  </p><p>
   Les langages procéduraux sont installées par base. Néanmoins, un
   langage peut être installé dans la base de données
   <code class="literal">template1</code>, ce qui le rend automatiquement disponible
   dans toutes les bases de données créées par la suite.
  </p></div>

## Exemples { id="SQL-CREATELANGUAGE-EXAMPLES" }

<div class="pgContent"><p>
   Voici une séquence minimale pour créer un langage de procédures :
   </p></div>

```sql
CREATE FUNCTION plsample_call_handler() RETURNS language_handler
    AS '$libdir/plsample'
    LANGUAGE C;
CREATE LANGUAGE plsample
    HANDLER plsample_call_handler;
  
```

<div class="pgContent"><p>
  Habituellement, cela devrait être écrit dans le script de création de
  l'extension, et les utilisateurs feraient ceci pour installer
  l'extension :
  </p></div>

```sql
CREATE EXTENSION plsample;
  
```

<div class="pgContent"><p>
 </p></div>

## Compatibilité { id="SQL-CREATELANGUAGE-COMPAT" }

<div class="pgContent"><p>
  <code class="command">CREATE LANGUAGE</code> est une extension de
  <span class="productname">PostgreSQL</span>.
 </p></div>

## Voir aussi { id="id-1.9.3.70.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-alterlanguage.html" title="ALTER LANGUAGE"><span class="refentrytitle">ALTER LANGUAGE</span></a>, <a class="xref" href="sql-createfunction.html" title="CREATE FUNCTION"><span class="refentrytitle">CREATE FUNCTION</span></a>, <a class="xref" href="sql-droplanguage.html" title="DROP LANGUAGE"><span class="refentrytitle">DROP LANGUAGE</span></a>, <a class="xref" href="sql-grant.html" title="GRANT"><span class="refentrytitle" id="SQL-GRANT-TITLE">GRANT</span></a>, <a class="xref" href="sql-revoke.html" title="REVOKE"><span class="refentrytitle">REVOKE</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-createindex.html" title="CREATE INDEX"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE INDEX</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/sql-createlanguage.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-creatematerializedview.html" title="CREATE MATERIALIZED VIEW">CREATE MATERIALIZED VIEW <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/sql-createlanguage.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/create_language.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
