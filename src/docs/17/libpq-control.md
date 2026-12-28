---
title: "32.11. Fonctions de contrôle"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="libpq.html"><span class="application">libpq</span>  --  Bibliothèque C</a></span> » <span class="breadcrumb-node">Fonctions de contrôle</span><div class="supported-versions">Supported Versions: <a href="../18/libpq-control.html">18</a> / <strong>17</strong> / <a href="../16/libpq-control.html">16</a> / <a href="../15/libpq-control.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="libpq-copy.html" title="32.10. Fonctions associées à la commande COPY"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 32.10. Fonctions associées à la commande COPY</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="libpq.html" title="Chapitre 32. libpq  --  Bibliothèque C"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/libpq-control.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="libpq-misc.html" title="32.12. Fonctions diverses">32.12. Fonctions diverses <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 32\.11\. Fonctions de contrôle { id="LIBPQ-CONTROL" }

<div class="pgContent"><p>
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
      <a class="xref" href="libpq-status.html#LIBPQ-PQERRORMESSAGE">
      <code class="function">PQerrorMessage</code>
      
     </a> et <a class="xref" href="libpq-exec.html#LIBPQ-PQRESULTERRORMESSAGE"><code class="function">PQresultErrorMessage</code></a>.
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
      messages renvoyées par <a class="xref" href="libpq-status.html#LIBPQ-PQERRORMESSAGE">
      <code class="function">PQerrorMessage</code>
      
     </a>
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
      message sont disponibles dans <a class="xref" href="protocol-message-formats.html" title="53.7. Formats de message">Section 53.7</a>.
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
     </p></dd></dl></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="libpq-copy.html" title="32.10. Fonctions associées à la commande COPY"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 32.10. Fonctions associées à la commande COPY</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="libpq.html" title="Chapitre 32. libpq  --  Bibliothèque C"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/libpq-control.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="libpq-misc.html" title="32.12. Fonctions diverses">32.12. Fonctions diverses <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/libpq-control.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/libpq.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
