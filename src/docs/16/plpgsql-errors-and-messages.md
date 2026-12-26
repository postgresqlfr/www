<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>43.9. Erreurs et messages</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="plpgsql-transactions.html" title="43.8. Gestion des transactions" /><link rel="next" href="plpgsql-trigger.html" title="43.10. Fonctions trigger" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="plpgsql.html"><span class="application">PL/pgSQL</span>  --  Langage de procédures <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Erreurs et messages</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="plpgsql-transactions.html" title="43.8. Gestion des transactions">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="plpgsql.html" title="Chapitre 43. PL/pgSQL  --  Langage de procédures SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="plpgsql-trigger.html" title="43.10. Fonctions trigger">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">43.8. Gestion des transactions </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 43.10. Fonctions trigger</td></tr></table></div><div class="sect1" id="PLPGSQL-ERRORS-AND-MESSAGES"><div class="titlepage"><div><div><h2 class="title" style="clear: both">43.9. Erreurs et messages <a href="#PLPGSQL-ERRORS-AND-MESSAGES" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="plpgsql-errors-and-messages.html#PLPGSQL-STATEMENTS-RAISE">43.9.1. Rapporter des erreurs et messages</a></span></dt><dt><span class="sect2"><a href="plpgsql-errors-and-messages.html#PLPGSQL-STATEMENTS-ASSERT">43.9.2. Vérification d'assertions</a></span></dt></dl></div><div class="sect2" id="PLPGSQL-STATEMENTS-RAISE"><div class="titlepage"><div><div><h3 class="title">43.9.1. Rapporter des erreurs et messages <a href="#PLPGSQL-STATEMENTS-RAISE" class="id_link">#</a></h3></div></div></div><a id="id-1.8.8.11.2.2" class="indexterm"></a><a id="id-1.8.8.11.2.3" class="indexterm"></a><p>
    Utilisez l'instruction <code class="command">RAISE</code> pour rapporter des messages et
    lever des erreurs.

    </p><pre class="synopsis">RAISE [<span class="optional"> <em class="replaceable"><code>niveau</code></em> </span>] '<em class="replaceable"><code>format</code></em>' [<span class="optional">, <em class="replaceable"><code>expression</code></em> [<span class="optional">, ...</span>]</span>] [<span class="optional"> USING <em class="replaceable"><code>option</code></em> = <em class="replaceable"><code>expression</code></em> [<span class="optional">, ... </span>] </span>];
RAISE [<span class="optional"> <em class="replaceable"><code>niveau</code></em> </span>] <em class="replaceable"><code>nom_condition</code></em> [<span class="optional"> USING <em class="replaceable"><code>option</code></em> = <em class="replaceable"><code>expression</code></em> [<span class="optional">, ... </span>] </span>];
RAISE [<span class="optional"> <em class="replaceable"><code>niveau</code></em> </span>] SQLSTATE '<em class="replaceable"><code>état_sql</code></em>' [<span class="optional"> USING <em class="replaceable"><code>option</code></em> = <em class="replaceable"><code>expression</code></em> [<span class="optional">, ... </span>] </span>];
RAISE [<span class="optional"> <em class="replaceable"><code>niveau</code></em> </span>] USING <em class="replaceable"><code>option</code></em> = <em class="replaceable"><code>expression</code></em> [<span class="optional">, ... </span>];
RAISE ;
    </pre><p>

    L'option <em class="replaceable"><code>niveau</code></em> indique la
    sévérité de l'erreur. Les niveaux autorisés sont <code class="literal">DEBUG</code>,
    <code class="literal">LOG</code>, <code class="literal">INFO</code>, <code class="literal">NOTICE</code>,
    <code class="literal">WARNING</code> et <code class="literal">EXCEPTION</code>, ce dernier étant
    la valeur par défaut.
    <code class="literal">EXCEPTION</code> lève une erreur (ce qui annule habituellement
    la transaction en cours). Les autres niveaux ne font que générer des messages aux
    différents niveaux de priorité.
    Les variables de configuration <a class="xref" href="runtime-config-logging.html#GUC-LOG-MIN-MESSAGES">log_min_messages</a> et
    <a class="xref" href="runtime-config-client.html#GUC-CLIENT-MIN-MESSAGES">client_min_messages</a> contrôlent l'envoi de messages
    dans les traces, au client ou aux deux. Voir le
    <a class="xref" href="runtime-config.html" title="Chapitre 20. Configuration du serveur">Chapitre 20</a> pour plus d'informations.
   </p><p>
    Après <em class="replaceable"><code>niveau</code></em>, vous pouvez
    écrire un <em class="replaceable"><code>format</code></em>
    (qui doit être une chaîne litérale, pas une expression). La chaîne format
    indique le texte du message d'erreur à rapporter. Elle peut être suivie
    par des expressions optionnelles à insérer dans le message. Dans la chaîne,
    <code class="literal">%</code> est remplacé par la représentation de la valeur du
    prochain argument. Écrivez <code class="literal">%%</code> pour saisir un
    <code class="literal">%</code> litéral.
    Le nombre des arguments doit correspondre au nombre de
    <code class="literal">%</code> dans la chaîne format, sinon une erreur est
    levée durant la compilation de la fonction.
   </p><p>
    Dans cet exemple, la valeur de <code class="literal">v_job_id</code> remplace le <code class="literal">%</code>
    dans la chaîne.
    </p><pre class="programlisting">RAISE NOTICE 'Appel de cs_creer_job(%)', v_job_id;
    </pre><p>
   </p><p>
    Vous pouvez attacher des informations supplémentaires au rapport d'erreur
    en écrivant <code class="literal">USING</code> suivi par des éléments <em class="replaceable"><code>option</code></em> = <em class="replaceable"><code>expression</code></em>. Chaque
    <em class="replaceable"><code>expression</code></em> peut valoir n'importe
    quel expression sous forme de chaîne. Les mots clés autorisés <em class="replaceable"><code>option</code></em> sont :

    </p><div class="variablelist" id="RAISE-USING-OPTIONS"><dl class="variablelist"><dt id="RAISE-USING-OPTION-MESSAGE"><span class="term"><code class="literal">MESSAGE</code></span> <a href="#RAISE-USING-OPTION-MESSAGE" class="id_link">#</a></dt><dd><p>Configure le texte du message d'erreur. Cette option ne peut pas
        être utilisée dans la forme d'un <code class="command">RAISE</code> qui inclut
        une chaîne de format avec <code class="literal">USING</code>.</p></dd><dt id="RAISE-USING-OPTION-DETAIL"><span class="term"><code class="literal">DETAIL</code></span> <a href="#RAISE-USING-OPTION-DETAIL" class="id_link">#</a></dt><dd><p>Fournit un message de détail sur l'erreur.</p></dd><dt id="RAISE-USING-OPTION-HINT"><span class="term"><code class="literal">HINT</code></span> <a href="#RAISE-USING-OPTION-HINT" class="id_link">#</a></dt><dd><p>Fournit un message de conseil sur l'erreur.</p></dd><dt id="RAISE-USING-OPTION-ERRCODE"><span class="term"><code class="literal">ERRCODE</code></span> <a href="#RAISE-USING-OPTION-ERRCODE" class="id_link">#</a></dt><dd><p>Spécifie le code d'erreur (SQLSTATE) à rapporter, soit par son nom
        de condition comme indiqué dans <a class="xref" href="errcodes-appendix.html" title="Annexe A. Codes d'erreur de PostgreSQL">Annexe A</a>, soit
        directement sous la forme d'un code SQLSTATE sur cinq caractères.</p></dd><dt id="RAISE-USING-OPTION-COLUMN"><span class="term"><code class="literal">COLUMN</code><br /></span><span class="term"><code class="literal">CONSTRAINT</code><br /></span><span class="term"><code class="literal">DATATYPE</code><br /></span><span class="term"><code class="literal">TABLE</code><br /></span><span class="term"><code class="literal">SCHEMA</code></span> <a href="#RAISE-USING-OPTION-COLUMN" class="id_link">#</a></dt><dd><p>Fournit le nom de l'objet.</p></dd></dl></div><p>
   </p><p>
    Cet exemple annulera la transaction avec le message d'erreur et l'astuce
    donnés :
    </p><pre class="programlisting">
RAISE EXCEPTION 'Nonexistent ID --&gt; %', user_id
   USING HINT = 'Please check your user id';
   </pre><p>
  </p><p>
   Ces deux exemples affichent des façons équivalentes pour initialiser
   SQLSTATE :
   </p><pre class="programlisting">
RAISE 'Duplicate user ID: %', user_id USING ERRCODE = 'unique_violation';
RAISE 'Duplicate user ID: %', user_id USING ERRCODE = '23505';
   </pre><p>
  </p><p>
   Il existe une deuxième syntaxe <code class="command">RAISE</code> pour laquelle
   l'argument principale est le nom de la condition ou le SQLSTATE à rapporter,
   par exemple :
   </p><pre class="programlisting">
RAISE division_by_zero;
RAISE SQLSTATE '22012';
   </pre><p>
   Dans cette syntaxe, <code class="literal">USING</code> peut être utilisé pour fournir
   un message d'erreur, un détail ou une astuce personnalisée. Voici une autre
   façon de faire l'exemple précédent :
   </p><pre class="programlisting">
RAISE unique_violation USING MESSAGE = 'Duplicate user ID: ' || user_id;
   </pre><p>
  </p><p>
   Une autre variante est d'écrire <code class="literal">RAISE USING</code> ou <code class="literal">RAISE
    <em class="replaceable"><code>niveau</code></em> USING</code> et de placer
   tout le reste dans la liste <code class="literal">USING</code>.
  </p><p>
   La dernière variante de <code class="command">RAISE</code> n'a aucun paramètre. Cette
   forme peut seulement être utilisée dans un bloc <code class="literal">BEGIN</code>
   d'une clause <code class="literal">EXCEPTION</code> ; cela fait que l'erreur est
   renvoyée.
  </p><div class="note"><h3 class="title">Note</h3><p>
    Avant <span class="productname">PostgreSQL</span> 9.1,
    <code class="command">RAISE</code> sans paramètres était interprété comme
    un renvoi de l'erreur à partir du bloc contenant le gestionnaire
    actif d'exceptions. Du coup, une clause <code class="literal">EXCEPTION</code>
    imbriquée dans ce gestionnaire ne la récupérerait pas, même si le
    <code class="command">RAISE</code> était intégrée dans le bloc de la clause
    <code class="literal">EXCEPTION</code>. C'était très surprenant et
    incompatible avec PL/SQL d'Oracle.
   </p></div><p>
   Si aucun nom de condition ou SQLSTATE n'est indiqué dans une commande
   <code class="command">RAISE EXCEPTION</code>, la valeur par défaut est d'utiliser
   <code class="literal">raise_exception</code> (<code class="literal">P0001</code>). Si aucun
   message texte n'est indiqué, la valeur par défaut est d'utiliser le nom
   de la condition ou le SQLSTATE comme texte de message.
  </p><div class="note"><h3 class="title">Note</h3><p>
    Lors de la spécification du code d'erreur par un code SQLSTATE, vous n'êtes
    pas limité aux codes d'erreur prédéfinis, mais pouvez sélectionner tout
    code d'erreur consistant en cinq chiffres et/ou des lettres ASCII
    majuscules, autre que <code class="literal">00000</code>. Il est recommandé d'éviter
    d'envoyer des codes d'erreur qui se terminent avec trois zéros car il y a
    des codes de catégorie, et peuvent seulement être récupérés en filtrant
    la catégorie complète.
   </p></div></div><div class="sect2" id="PLPGSQL-STATEMENTS-ASSERT"><div class="titlepage"><div><div><h3 class="title">43.9.2. Vérification d'assertions <a href="#PLPGSQL-STATEMENTS-ASSERT" class="id_link">#</a></h3></div></div></div><a id="id-1.8.8.11.3.2" class="indexterm"></a><a id="id-1.8.8.11.3.3" class="indexterm"></a><a id="id-1.8.8.11.3.4" class="indexterm"></a><p>
   L'instruction <code class="command">ASSERT</code> est un moyen pratique
   d'insérer dans les fonctions <span class="application">PL/pgSQL</span>
   des vérifications d'assertions.

   </p><pre class="synopsis">
ASSERT <em class="replaceable"><code>condition</code></em> [<span class="optional"> , <em class="replaceable"><code>message</code></em> </span>];
   </pre><p>

   La <em class="replaceable"><code>condition</code></em>
   est une expression booléenne qui est censée être toujours
   vraie. Si c'est le cas, l'instruction <code class="command">ASSERT</code>
   ne fait rien. Si le résultat est faux ou NULL, alors une
   exception <code class="literal">ASSERT_FAILURE</code> est levée (si
   une erreur survient lors de l'évaluation de la <em class="replaceable"><code>condition</code></em>, elle est rapportée
   normalement).
  </p><p>
   Si le <em class="replaceable"><code>message</code></em>
   optionnel est fourni, cela doit être une expression dont
   le résultat (si non NULL) remplacera le message d'erreur (par
   défaut <span class="quote">« <span class="quote">assertion failed</span> »</span>) si la <em class="replaceable"><code>condition</code></em> est fausse. L'expression
   <em class="replaceable"><code>message</code></em> n'est pas
   évaluée dans le cas normal où l'assertion est vraie.
  </p><p>
   La vérification des assertions peut être activée
   ou désactivée via le paramètre de configuration
   <code class="literal">plpgsql.check_asserts</code> qui prend une valeur
   booléenne, par défaut à <code class="literal">on</code>. Si ce
   paramètre est à <code class="literal">off</code> alors l'instruction
   <code class="command">ASSERT</code> ne fait rien.
  </p><p>
   Notez que l'instruction <code class="command">ASSERT</code> sert à
   détecter des erreurs de programmation, pas à rapporter des
   erreurs ordinaires. Pour cela, veuillez utiliser l'instruction
   <code class="command">RAISE</code> décrite ci-dessus.
  </p></div></div></div></body></html>