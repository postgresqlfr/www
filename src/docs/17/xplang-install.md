---
title: "40.1. Installation des langages de procédures"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="xplang.html">Langages de procédures</a></span> » <span class="breadcrumb-node">Installation des langages de procédures</span><div class="supported-versions">Supported Versions: <a href="../18/xplang-install.html">18</a> / <strong>17</strong> / <a href="../16/xplang-install.html">16</a> / <a href="../15/xplang-install.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="xplang.html" title="Chapitre 40. Langages de procédures"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 40. Langages de procédures</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="xplang.html" title="Chapitre 40. Langages de procédures"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/xplang-install.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="plpgsql.html" title="Chapitre 41. PL/pgSQL  --  Langage de procédures SQL">Chapitre 41. PL/pgSQL  --  Langage de procédures SQL <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 40\.1\. Installation des langages de procédures { id="XPLANG-INSTALL" }

<div class="pgContent"><p>
   Un langage de procédures doit être <span class="quote">« <span class="quote">installé</span> »</span> dans toute base
   de données amenée à l'utiliser. Les langages de procédures
   installés dans la base de données <code class="literal">template1</code> sont automatiquement
   disponibles dans toutes les bases de données créées par la suite.
   <code class="command">CREATE DATABASE</code> recopie en effet toutes les informations
   disponibles dans la base <code class="literal">template1</code>.
   Il est ainsi possible pour l'administrateur de définir, par base,
   les langages disponibles et d'en rendre certains disponibles
   par défaut.
  </p><p>
   Pour les langages fournis avec la distribution standard, l'installation
   dans la base courante se fait simplement par l'exécution de la commande
   <code class="command">CREATE EXTENSION</code> <em class="replaceable"><code>langage</code></em>.
   La procédure manuelle décrite ci-dessous n'est recommandée que pour
   installer des langages qui ne sont pas disponibles sous la forme
   d'extensions.
  </p><div class="procedure" id="id-1.8.7.6.4"><p class="title"><strong>
    Installation manuelle de langages de procédures
   </strong></p><p>
    Un langage de procédures s'installe en cinq étapes effectuées
    obligatoirement par le superutilisateur des bases de données.
    Dans la plupart des cas, les commandes SQL nécessaires doivent être
    placées dans un script d'installation d'une <span class="quote">« <span class="quote">extension</span> »</span>,
    pour que la commande <code class="command">CREATE EXTENSION</code> puisse être
    utilisé pour installer le langage.
   </p><ol class="procedure" type="1"><li class="step" id="XPLANG-INSTALL-CR1"><p>
     La bibliothèque partagée du gestionnaire de langage doit être
     compilée et installée dans le répertoire de bibliothèques approprié.
     Cela se déroule comme la construction et l'installation de modules
     de classiques fonctions C utilisateur ; voir la <a class="xref" href="xfunc-c.html#DFUNC" title="36.10.5. Compiler et lier des fonctions chargées dynamiquement">Section 36.10.5</a>. Il arrive souvent que le gestionnaire du langage dépende
     d'une bibliothèque externe fournissant le moteur de langage ; dans
     ce cas, elle doit aussi être installée.
    </p></li><li class="step" id="XPLANG-INSTALL-CR2"><p>
     Le gestionnaire doit être déclaré par la commande
     </p><pre class="synopsis">CREATE FUNCTION <em class="replaceable"><code>nom_fonction_gestionnaire</code></em>()
    RETURNS gestionnaire_langage
    AS '<em class="replaceable"><code>chemin-vers-objet-partagé</code></em>'
    LANGUAGE C STRICT;
     </pre><p>
     Le type de retour spécial <code class="type">gestionnaire_langage</code> indique au
     système que cette fonction ne renvoie pas un type de données <acronym class="acronym">SQL</acronym> et n'est, de ce fait, pas utilisable
     directement dans des expressions <acronym class="acronym">SQL</acronym>.
    </p></li><li class="step" id="XPLANG-INSTALL-CR3"><p>
     En option, le gestionnaire de langages peut fournir une fonction de
     gestion <span class="quote">« <span class="quote">en ligne</span> »</span> qui permet l'exécution de blocs de code
     anonyme (commandes <a class="link" href="sql-do.html" title="DO"><code class="command">DO</code></a>)
     écrits dans ce langage. Si
     une fonction de gestion en ligne est fourni par le langage, déclarez-le
     avec une commande comme
     </p><pre class="synopsis">
CREATE FUNCTION <em class="replaceable"><code>nom_fonction_en_ligne</code></em>(internal)
    RETURNS void
    AS '<em class="replaceable"><code>chemin-vers-objet-partagé</code></em>'
    LANGUAGE C;
     </pre><p>
    </p></li><li class="step" id="XPLANG-INSTALL-CR4"><p>
     En option, le gestionnaire de langages peut fournir une fonction de
     <span class="quote">« <span class="quote">validation</span> »</span> qui vérifie la définition d'une fonction sans
     réellement l'exécuter. La fonction de validation, si elle existe, est
     appelée par <code class="command">CREATE FUNCTION</code>. Si une telle fonction
     est fournie par le langage, elle sera déclarée avec une commande de la forme
     </p><pre class="synopsis">CREATE FUNCTION <em class="replaceable"><code>nom_fonction_validation</code></em>(oid)
    RETURNS void
    AS '<em class="replaceable"><code>chemin-vers-objet-partagé</code></em>'
    LANGUAGE C;
     </pre><p>
    </p></li><li class="step" id="XPLANG-INSTALL-CR5"><p>
     Le LP doit être déclaré par la commande
     </p><pre class="synopsis">CREATE [<span class="optional">TRUSTED</span>] LANGUAGE <em class="replaceable"><code>nom_langage</code></em>
    HANDLER <em class="replaceable"><code>nom_fonction_gestionnaire</code></em>
    [<span class="optional">INLINE <em class="replaceable"><code>nom_fonction_en_ligne</code></em></span>]
    [<span class="optional">VALIDATOR <em class="replaceable"><code>nom_fonction_valideur</code></em></span>] ;
     </pre><p>
     Le mot clé optionnel <code class="literal">TRUSTED</code> (autrement dit, digne de
     confiance) indique que le langage n'autorise pas l'accès à des données
     normalement inaccessible à cet utilisateur. Les langages de confiance
     sont conçus pour les utilisateurs standards de la base de données,
     c'est-à-dire ceux qui ne sont pas superutilisateurs, et les autorisent à
     créer en tout sécurité des fonctions et des procédures.
     Les fonctions en langage de procédures étant exécutées au sein du serveur,
     le paramètre <code class="literal">TRUSTED</code> ne devrait être
     positionné que pour les langages n'accédant pas aux organes internes
     du serveur ou au système de fichiers. Les langages
     <span class="application">PL/pgSQL</span>,
     <span class="application">PL/Tcl</span>, et
     <span class="application">PL/Perl</span>
     sont considérés comme dignes de confiance ; les langages
     <span class="application">PL/TclU</span>,
     <span class="application">PL/PerlU</span>, et
     <span class="application">PL/PythonU</span>
     sont conçus pour fournir des fonctionnalités illimitées et
     <span class="emphasis"><em>ne</em></span> devraient <span class="emphasis"><em>pas</em></span> être
     marqués dignes de confiance.
    </p></li></ol></div><p>
   L'<a class="xref" href="xplang-install.html#XPLANG-INSTALL-EXAMPLE" title="Exemple 40.1. Installation manuelle de PL/Perl">Exemple 40.1</a> présente le fonctionnement de
   la procédure
   d'installation manuelle du langage <span class="application">PL/Perl</span>.
  </p><div class="example" id="XPLANG-INSTALL-EXAMPLE"><p class="title"><strong>Exemple 40.1. Installation manuelle de <span class="application">PL/Perl</span></strong></p><div class="example-contents"><p>
    La commande suivante indique au serveur l'emplacement
    de la bibliothèque partagée pour la fonction de gestion des appels du
    langage <span class="application">PL/Perl</span>.

    </p><pre class="programlisting">CREATE FUNCTION plperl_call_handler() RETURNS language_handler AS
    '$libdir/plperl' LANGUAGE C;
    </pre><p>
   </p><p>
    <span class="application">PL/Perl</span> a une fonction de gestion en ligne
    et une fonction de validation, donc nous déclarons aussi celles-ci :

    </p><pre class="programlisting">CREATE FUNCTION plperl_inline_handler(internal) RETURNS void AS
    '$libdir/plperl' LANGUAGE C STRICT;

CREATE FUNCTION plperl_validator(oid) RETURNS void AS
    '$libdir/plperl' LANGUAGE C STRICT;
    </pre><p>
   </p><p>
    La commande :
    </p><pre class="programlisting">CREATE TRUSTED LANGUAGE plperl
    HANDLER plperl_call_handler
    INLINE plperl_inline_handler
    VALIDATOR plperl_validator;
    </pre><p>
    indique l'évocation des fonctions précédentes pour les fonctions et
    procédures lorsque l'attribut de langage est  <code class="literal">plperl</code>.
   </p></div></div><br class="example-break" /><p>
   Lors de l'installation par défaut de <span class="productname">PostgreSQL</span>,
   le gestionnaire du langage <span class="application">PL/pgSQL</span> est
   compilé et installé dans le répertoire des bibliothèques
   (<span class="quote">« <span class="quote">lib</span> »</span>) ; de plus, le langage <span class="application">PL/pgSQL</span>
   est installé dans toutes les bases de données. Si le support de
   <span class="application">Tcl</span> est configuré, les gestionnaires pour
   <span class="application">PL/Tcl</span> et <span class="application">PL/TclU</span>
   sont construits et installés dans le répertoire des bibliothèques mais le
   langage lui-même n'est pas installé par défaut dans les bases de données.
   De la même façon, les gestionnaires pour <span class="application">PL/Perl</span>
   et <span class="application">PL/PerlU</span> sont construits et installés si le
   support de Perl est configuré et le gestionnaire pour
   <span class="application">PL/PythonU</span> est installé si le support de Python
   est configuré mais ces langages ne sont pas installés par défaut.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="xplang.html" title="Chapitre 40. Langages de procédures"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 40. Langages de procédures</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="xplang.html" title="Chapitre 40. Langages de procédures"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/xplang-install.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="plpgsql.html" title="Chapitre 41. PL/pgSQL  --  Langage de procédures SQL">Chapitre 41. PL/pgSQL  --  Langage de procédures SQL <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/xplang-install.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/xplang.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
