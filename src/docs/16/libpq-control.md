<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>34.11. Fonctions de contrôle</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="libpq-copy.html" title="34.10. Fonctions associées à la commande COPY" /><link rel="next" href="libpq-misc.html" title="34.12. Fonctions diverses" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="libpq.html"><span class="application">libpq</span>  --  Bibliothèque C</a></span> » <span class="breadcrumb-node">Fonctions de contrôle</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="libpq-copy.html" title="34.10. Fonctions associées à la commande COPY">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="libpq.html" title="Chapitre 34. libpq  --  Bibliothèque C">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="libpq-misc.html" title="34.12. Fonctions diverses">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">34.10. Fonctions associées à la commande <code class="command">COPY</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 34.12. Fonctions diverses</td></tr></table></div><div class="sect1" id="LIBPQ-CONTROL"><div class="titlepage"><div><div><h2 class="title" style="clear: both">34.11. Fonctions de contrôle <a href="#LIBPQ-CONTROL" class="id_link">#</a></h2></div></div></div><p>
   Ces fonctions contrôlent divers détails du comportement de
   <span class="application">libpq</span>.
  </p><div class="variablelist"><dl class="variablelist"><dt id="LIBPQ-PQCLIENTENCODING"><span class="term">
     <code class="function">PQclientEncoding</code>
     <a id="id-1.7.3.18.3.1.1.2" class="indexterm"></a>
    </span> <a href="#LIBPQ-PQCLIENTENCODING" class="id_link">#</a></dt><dd><p>
      Renvoie l'encodage client.
      </p><pre class="synopsis">
      int PQclientEncoding(const PGconn *<em class="replaceable"><code>conn</code></em>);
      </pre><p>

      Notez qu'il renvoie l'ID de l'encodage, pas une chaîne symbolique
      telle que <code class="literal">EUC_JP</code>. Renvoie -1 en cas d'échec. Pour
      convertir un ID d'encodage en nom, vous pouvez utiliser :

      </p><pre class="synopsis">
       char *pg_encoding_to_char(int <em class="replaceable"><code>encoding_id</code></em>);
      </pre><p>
     </p></dd><dt id="LIBPQ-PQSETCLIENTENCODING"><span class="term">
     <code class="function">PQsetClientEncoding</code>
     <a id="id-1.7.3.18.3.2.1.2" class="indexterm"></a>
    </span> <a href="#LIBPQ-PQSETCLIENTENCODING" class="id_link">#</a></dt><dd><p>
      Configure l'encodage client.
      </p><pre class="synopsis">
      int PQsetClientEncoding(PGconn *<em class="replaceable"><code>conn</code></em>, const char *<em class="replaceable"><code>encoding</code></em>);
      </pre><p>

      <em class="replaceable"><code>conn</code></em> est la connexion au serveur, et
      <em class="replaceable"><code>encoding</code></em> est l'encodage que vous voulez
      utiliser. Si la fonction initialise l'encodage avec succès, elle
      renvoie 0, sinon -1. L'encodage en cours pour cette connexion peut être
      déterminé en utilisant <a class="xref" href="libpq-control.html#LIBPQ-PQCLIENTENCODING">
     <code class="function">PQclientEncoding</code>
     
    </a>.
     </p></dd><dt id="LIBPQ-PQSETERRORVERBOSITY"><span class="term"><code class="function">PQsetErrorVerbosity</code><a id="id-1.7.3.18.3.3.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQSETERRORVERBOSITY" class="id_link">#</a></dt><dd><p>
      Détermine la verbosité des messages renvoyés par
      <a class="xref" href="libpq-status.html#LIBPQ-PQERRORMESSAGE"><code class="function">PQerrorMessage</code></a> et <a class="xref" href="libpq-exec.html#LIBPQ-PQRESULTERRORMESSAGE"><code class="function">PQresultErrorMessage</code></a>.
      </p><pre class="synopsis">typedef enum
       {
           PQERRORS_TERSE,
           PQERRORS_DEFAULT,
           PQERRORS_VERBOSE,
           PQERRORS_SQLSTATE
       } PGVerbosity;

       PGVerbosity PQsetErrorVerbosity(PGconn *conn, PGVerbosity verbosity);
      </pre><p>
      <a class="xref" href="libpq-control.html#LIBPQ-PQSETERRORVERBOSITY"><code class="function">PQsetErrorVerbosity</code></a> initialise le mode de verbosité, renvoyant le
      paramétrage précédant de cette connexion. Dans le mode
      <em class="firstterm">TERSE</em>, les
      messages renvoyés incluent seulement la sévérité, le texte principal et la
      position ; ceci tiendra normalement sur une seule ligne. Le mode
      <em class="firstterm">DEFAULT</em> produit des messages qui incluent ces champs ainsi que les champs détail,
      astuce ou contexte (ils pourraient être sur plusieurs lignes). Le mode
      <em class="firstterm">VERBOSE</em> inclut tous les champs disponibles. Le mode
      <em class="firstterm">SQLSTATE</em> inclut seulement la sévérité de l'erreur
      et le code d'erreur <code class="symbol">SQLSTATE</code>, s'il est disponible (dans le
      cas contraire, la sortie est identique au mode <em class="firstterm">TERSE</em>).
     </p><p>
      Modifier la verbosité
      n'affecte pas les messages disponibles à partir d'objets
      <code class="structname">PGresult</code> déjà existants, seulement ceux créés après.
      (Mais voyez <a class="xref" href="libpq-exec.html#LIBPQ-PQRESULTVERBOSEERRORMESSAGE"><code class="function">PQresultVerboseErrorMessage</code></a> si vous voulez
      afficher une erreur précédente avec une verbosité différente).
     </p></dd><dt id="LIBPQ-PQSETERRORCONTEXTVISIBILITY"><span class="term">
     <code class="function">PQsetErrorContextVisibility</code>
     <a id="id-1.7.3.18.3.4.1.2" class="indexterm"></a>
    </span> <a href="#LIBPQ-PQSETERRORCONTEXTVISIBILITY" class="id_link">#</a></dt><dd><p>
      Détermine la gestion des champs <code class="literal">CONTEXT</code> dans les
      messages renvoyées par <a class="xref" href="libpq-status.html#LIBPQ-PQERRORMESSAGE"><code class="function">PQerrorMessage</code></a>
      et <a class="xref" href="libpq-exec.html#LIBPQ-PQRESULTERRORMESSAGE"><code class="function">PQresultErrorMessage</code></a>.
      </p><pre class="synopsis">
typedef enum
{
    PQSHOW_CONTEXT_NEVER,
    PQSHOW_CONTEXT_ERRORS,
    PQSHOW_CONTEXT_ALWAYS
} PGContextVisibility;

PGContextVisibility PQsetErrorContextVisibility(PGconn *conn, PGContextVisibility show_context);
      </pre><p>

      <a class="xref" href="libpq-control.html#LIBPQ-PQSETERRORCONTEXTVISIBILITY">
     <code class="function">PQsetErrorContextVisibility</code>
     
    </a> configure le mode
      d'affichage du contexte, renvoyant la précédente configuration de la
      connexion. Ce mode contrôle si le champ <code class="literal">CONTEXT</code> est
      inclus dans les messages. Le mode <em class="firstterm">NEVER</em> n'inclut jamais
      <code class="literal">CONTEXT</code>, alors que <em class="firstterm">ALWAYS</em> l'inclut
      en permanence s'il est disponible. Dans le mode par défaut,
      <em class="firstterm">ERRORS</em>, les champs <code class="literal">CONTEXT</code> sont
      inclus seulement pour les messages d'erreur, et non pas pour les messages
      d'informations et d'avertissements. (Cependant, si le paramètre verbosity est <em class="firstterm">TERSE</em>
      ou <em class="firstterm">SQLSTATE</em>, les champs <code class="literal">CONTEXT</code>
      sont omis quelque soit le contexte de mode d'affichage.)
     </p><p>
      La modification de ce mode n'affecte
      pas les messages disponibles à partir des objets
      <code class="structname">PGresult</code> déjà existants, seulement ceux créés
      après. (Cependant, voyez <a class="xref" href="libpq-exec.html#LIBPQ-PQRESULTVERBOSEERRORMESSAGE"><code class="function">PQresultVerboseErrorMessage</code></a>
      si vous voulez afficher une erreur précédente avec un mode d'affichage
      différent.)
     </p></dd><dt id="LIBPQ-PQTRACE"><span class="term"><code class="function">PQtrace</code><a id="id-1.7.3.18.3.5.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQTRACE" class="id_link">#</a></dt><dd><p>
      Active la trace de la communication entre client et serveur vers un
      fichier de débogage.
      </p><pre class="synopsis">void PQtrace(PGconn *conn, FILE *stream);
      </pre><p>
     </p><p>
      Chaque ligne consiste en : un horodatage optionnel, un indicateur
      de direction(<code class="literal">F</code> pour les messages du client au
      serveur ou <code class="literal">B</code> pour les messages du serveur au
      client), la longueur du message, le type du message et le contenu du
      message. Les champs autre que le contenu du message
      (horodatage, direction, longueur et type) sont séparés par une
      tabulation. Le contenu du message est séparé par un espace. Les chaînes
      du protocole sont entourées de guillemets doubles alors que les chaînes
      utilisées comme valeurs de données sont entourées de guillemets
      simples. Les caractères non affichables sont affichés sous la forme
      d'échappement hexadécimaux. Plus d'informations spécifique au type de
      message sont disponibles dans <a class="xref" href="protocol-message-formats.html" title="55.7. Formats de message">Section 55.7</a>.
     </p><div class="note"><h3 class="title">Note</h3><p>
       Sur Windows, si la bibliothèque <span class="application">libpq</span> et une
       application sont compilées avec des options différentes, cet appel de
       fonction fera planter l'application car la représentation interne des
       pointeurs <code class="literal">FILE</code> diffère. Spécifiquement, les options
       multi-threaded/single-threaded, release/debug et static/dynamic
       devraient être identiques pour la bibliothèque et les applications qui
       l'utilisent.
      </p></div></dd><dt id="LIBPQ-PQSETTRACEFLAGS"><span class="term"><code class="function">PQsetTraceFlags</code><a id="id-1.7.3.18.3.6.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQSETTRACEFLAGS" class="id_link">#</a></dt><dd><p>
      Contrôle le comportement des traces sur la communication client/serveur.
</p><pre class="synopsis">
void PQsetTraceFlags(PGconn *conn, int flags);
</pre><p>
     </p><p>
      <code class="literal">flags</code> contient des bits décrivant le mode
      opérationnel des traces. Si <code class="literal">flags</code> contient
      <code class="literal">PQTRACE_SUPPRESS_TIMESTAMPS</code>, alors l'horodatage
      n'est pas inclus lors de l'affichage de chaque message. Si
      <code class="literal">flags</code> contient
      <code class="literal">PQTRACE_REGRESS_MODE</code>, alors certains champs sont
      modifiés lors de la sortie de chaque message, comme par exemple l'OID
      de l'objet, pour rendre la sortie plus agréable à utiliser dans des
      environnements de tests. Cette fonction doit être appelée après l'appel
      à <code class="function">PQtrace</code>.
     </p></dd><dt id="LIBPQ-PQUNTRACE"><span class="term"><code class="function">PQuntrace</code><a id="id-1.7.3.18.3.7.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQUNTRACE" class="id_link">#</a></dt><dd><p>
      Désactive les traces commencées avec <a class="xref" href="libpq-control.html#LIBPQ-PQTRACE"><code class="function">PQtrace</code></a>.
      </p><pre class="synopsis">void PQuntrace(PGconn *conn);
      </pre><p>
     </p></dd></dl></div></div></div></body></html>