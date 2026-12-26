<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>42.1. Installation des langages de procédures</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="xplang.html" title="Chapitre 42. Langages de procédures" /><link rel="next" href="plpgsql.html" title="Chapitre 43. PL/pgSQL -- Langage de procédures SQL" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="xplang.html">Langages de procédures</a></span> » <span class="breadcrumb-node">Installation des langages de procédures</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="xplang.html" title="Chapitre 42. Langages de procédures">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="xplang.html" title="Chapitre 42. Langages de procédures">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="plpgsql.html" title="Chapitre 43. PL/pgSQL  --  Langage de procédures SQL">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 42. Langages de procédures </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 43. <span class="application">PL/pgSQL</span>  --  Langage de procédures <acronym class="acronym">SQL</acronym></td></tr></table></div><div class="sect1" id="XPLANG-INSTALL"><div class="titlepage"><div><div><h2 class="title" style="clear: both">42.1. Installation des langages de procédures <a href="#XPLANG-INSTALL" class="id_link">#</a></h2></div></div></div><p>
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
     de classiques fonctions C utilisateur ; voir la <a class="xref" href="xfunc-c.html#DFUNC" title="38.10.5. Compiler et lier des fonctions chargées dynamiquement">Section 38.10.5</a>. Il arrive souvent que le gestionnaire du langage dépende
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
   L'<a class="xref" href="xplang-install.html#XPLANG-INSTALL-EXAMPLE" title="Exemple 42.1. Installation manuelle de PL/Perl">Exemple 42.1</a> présente le fonctionnement de
   la procédure
   d'installation manuelle du langage <span class="application">PL/Perl</span>.
  </p><div class="example" id="XPLANG-INSTALL-EXAMPLE"><p class="title"><strong>Exemple 42.1. Installation manuelle de <span class="application">PL/Perl</span></strong></p><div class="example-contents"><p>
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
  </p></div></div></body></html>