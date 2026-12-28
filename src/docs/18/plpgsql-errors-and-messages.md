---
title: "41.9. Erreurs et messages"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="plpgsql.html"><span class="application">PL/pgSQL</span>  --  Langage de procédures <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Erreurs et messages</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/plpgsql-errors-and-messages.html">17</a> / <a href="../16/plpgsql-errors-and-messages.html">16</a> / <a href="../15/plpgsql-errors-and-messages.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="plpgsql-transactions.html" title="41.8. Gestion des transactions"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 41.8. Gestion des transactions</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="plpgsql.html" title="Chapitre 41. PL/pgSQL  --  Langage de procédures SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/plpgsql-errors-and-messages.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="plpgsql-trigger.html" title="41.10. Fonctions trigger">41.10. Fonctions trigger <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 41\.9\. Erreurs et messages { id="PLPGSQL-ERRORS-AND-MESSAGES" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="plpgsql-errors-and-messages.html#PLPGSQL-STATEMENTS-RAISE">41.9.1. Rapporter des erreurs et messages</a></span></dt><dt><span class="sect2"><a href="plpgsql-errors-and-messages.html#PLPGSQL-STATEMENTS-ASSERT">41.9.2. Vérification d'assertions</a></span></dt></dl></div></div>

### 41\.9\.1\. Rapporter des erreurs et messages { id="PLPGSQL-STATEMENTS-RAISE" }

<div class="pgContent"><a id="id-1.8.8.11.2.2" class="indexterm"></a><a id="id-1.8.8.11.2.3" class="indexterm"></a><p>
    Utilisez l'instruction <code class="command">RAISE</code> pour rapporter des messages et
    lever des erreurs.

    </p><pre class="synopsis">RAISE [<span class="optional"> <em class="replaceable"><code>niveau</code></em> </span>] '<em class="replaceable"><code>format</code></em>' [<span class="optional">, <em class="replaceable"><code>expression</code></em> [<span class="optional">, ... </span>]</span>] [<span class="optional"> USING <em class="replaceable"><code>option</code></em> { = | := } <em class="replaceable"><code>expression</code></em> [<span class="optional">, ... </span>] </span>];
RAISE [<span class="optional"> <em class="replaceable"><code>niveau</code></em> </span>] <em class="replaceable"><code>nom_condition</code></em> [<span class="optional"> USING <em class="replaceable"><code>option</code></em> { = | := } <em class="replaceable"><code>expression</code></em> [<span class="optional">, ... </span>] </span>];
RAISE [<span class="optional"> <em class="replaceable"><code>niveau</code></em> </span>] SQLSTATE '<em class="replaceable"><code>sqlstate</code></em>' [<span class="optional"> USING <em class="replaceable"><code>option</code></em> { = | := } <em class="replaceable"><code>expression</code></em> [<span class="optional">, ... </span>] </span>];
RAISE [<span class="optional"> <em class="replaceable"><code>niveau</code></em> </span>] USING <em class="replaceable"><code>option</code></em> { = | := } <em class="replaceable"><code>expression</code></em> [<span class="optional">, ... </span>];
RAISE;</pre><p>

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
    <a class="xref" href="runtime-config.html" title="Chapitre 19. Configuration du serveur">Chapitre 19</a> pour plus d'informations.
   </p><p>
    Dans la première variante de la syntaxe,
    après le <em class="replaceable"><code>niveau</code></em> s'il y en a,
    écrire une chaîne <em class="replaceable"><code>format</code></em>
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
    Dans la deuxième et la troisième variante de la syntaxe, <em class="replaceable"><code>nom_condition</code></em> et <em class="replaceable"><code>sqlstate</code></em> spécifient un nom de condition
    d'erreur ou un code SQLSTATE sur cinq caractères, respectivement. Voir <a class="xref" href="errcodes-appendix.html" title="Annexe A. Codes d'erreur de PostgreSQL">Annexe A</a> pour les noms valides de condition d'erreur et
    les codes SQLSTATE prédéfinis.
   </p><p>
    Voici des exemples d'utilisation de
    <em class="replaceable"><code>nom_condition</code></em>
    et <em class="replaceable"><code>sqlstate</code></em> :
</p><pre class="programlisting">
RAISE division_by_zero;
RAISE WARNING SQLSTATE '22012';
</pre><p>
   </p><p>
    Pour toutes ces variantes,
    vous pouvez attacher des informations supplémentaires au rapport d'erreur
    en écrivant <code class="literal">USING</code> suivi par des éléments <em class="replaceable"><code>option</code></em> = <em class="replaceable"><code>expression</code></em>. Chaque
    <em class="replaceable"><code>expression</code></em> peut valoir n'importe
    quel expression sous forme de chaîne. Les mots clés autorisés <em class="replaceable"><code>option</code></em> sont :

    </p><div class="variablelist" id="RAISE-USING-OPTIONS"><dl class="variablelist"><dt id="RAISE-USING-OPTION-MESSAGE"><span class="term"><code class="literal">MESSAGE</code></span> <a href="#RAISE-USING-OPTION-MESSAGE" class="id_link">#</a></dt><dd><p>Configure le texte du message d'erreur. Cette option ne peut pas
        être utilisée dans la première variante de syntaxe, car le message
        est déja fourni.</p></dd><dt id="RAISE-USING-OPTION-DETAIL"><span class="term"><code class="literal">DETAIL</code></span> <a href="#RAISE-USING-OPTION-DETAIL" class="id_link">#</a></dt><dd><p>Fournit un message de détail sur l'erreur.</p></dd><dt id="RAISE-USING-OPTION-HINT"><span class="term"><code class="literal">HINT</code></span> <a href="#RAISE-USING-OPTION-HINT" class="id_link">#</a></dt><dd><p>Fournit un message de conseil sur l'erreur.</p></dd><dt id="RAISE-USING-OPTION-ERRCODE"><span class="term"><code class="literal">ERRCODE</code></span> <a href="#RAISE-USING-OPTION-ERRCODE" class="id_link">#</a></dt><dd><p>Spécifie le code d'erreur (SQLSTATE) à rapporter, soit par son nom
        de condition comme indiqué dans <a class="xref" href="errcodes-appendix.html" title="Annexe A. Codes d'erreur de PostgreSQL">Annexe A</a>, soit
        directement sous la forme d'un code SQLSTATE sur cinq caractères.
	Cette option ne peut pas être utilisée dans les deuxième et troisième variante
	car le code d'erreur est déjà fourni.</p></dd><dt id="RAISE-USING-OPTION-COLUMN"><span class="term"><code class="literal">COLUMN</code><br /></span><span class="term"><code class="literal">CONSTRAINT</code><br /></span><span class="term"><code class="literal">DATATYPE</code><br /></span><span class="term"><code class="literal">TABLE</code><br /></span><span class="term"><code class="literal">SCHEMA</code></span> <a href="#RAISE-USING-OPTION-COLUMN" class="id_link">#</a></dt><dd><p>Fournit le nom de l'objet.</p></dd></dl></div><p>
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
   Une autre façon de produire le même résultat :
   </p><pre class="programlisting">
RAISE unique_violation USING MESSAGE = 'Duplicate user ID: ' || user_id;
   </pre><p>
  </p><p>
   Comme indiqué dans la quatrième variante de la syntaxe, il est aussi
   possible d'écrire <code class="literal">RAISE USING</code> ou <code class="literal">RAISE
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
   </p></div></div>

### 41\.9\.2\. Vérification d'assertions { id="PLPGSQL-STATEMENTS-ASSERT" }

<div class="pgContent"><a id="id-1.8.8.11.3.2" class="indexterm"></a><a id="id-1.8.8.11.3.3" class="indexterm"></a><a id="id-1.8.8.11.3.4" class="indexterm"></a><p>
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
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="plpgsql-transactions.html" title="41.8. Gestion des transactions"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 41.8. Gestion des transactions</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="plpgsql.html" title="Chapitre 41. PL/pgSQL  --  Langage de procédures SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/plpgsql-errors-and-messages.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="plpgsql-trigger.html" title="41.10. Fonctions trigger">41.10. Fonctions trigger <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/plpgsql-errors-and-messages.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/plpgsql.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
