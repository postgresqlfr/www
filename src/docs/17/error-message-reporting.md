---
title: "54.2. Reporter les erreurs dans le serveur"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="source.html">Conventions de codage pour PostgreSQL</a></span> » <span class="breadcrumb-node">Reporter les erreurs dans le serveur</span><div class="supported-versions">Supported Versions: <a href="../18/error-message-reporting.html">18</a> / <strong>17</strong> / <a href="../16/error-message-reporting.html">16</a> / <a href="../15/error-message-reporting.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="source-format.html" title="54.1. Formatage"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 54.1. Formatage</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="source.html" title="Chapitre 54. Conventions de codage pour PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/error-message-reporting.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="error-style-guide.html" title="54.3. Guide de style des messages d&#x27;erreur">54.3. Guide de style des messages d&#x27;erreur <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 54\.2\. Reporter les erreurs dans le serveur { id="ERROR-MESSAGE-REPORTING" }

<div class="pgContent"><a id="id-1.10.7.3.2" class="indexterm"></a><a id="id-1.10.7.3.3" class="indexterm"></a><p>
   Les messages d'erreur, d'alertes et de traces produites dans
   le code du serveur doivent être créés avec
   <code class="function">ereport</code> ou son ancien cousin <code class="function">elog</code>.
   L'utilisation de cette fonction est suffisamment complexe pour nécessiter
   quelques explications.
  </p><p>
   Il y a deux éléments requis pour chaque message : un niveau de
   sévérité (allant de <code class="literal">DEBUG</code> à <code class="literal">PANIC</code>,
   défini dans <code class="filename">src/include/utils/elog.h</code>) et un
   message texte primaire.  De plus, il y a des éléments optionnels,
   le plus commun d'entre eux est le code identifiant de l'erreur
   qui suit les conventions SQLSTATE des spécifications SQL.
   <code class="function">ereport</code> en elle-même n'est qu'une macro shell qui
   existe principalement pour des convenances syntaxiques faisant
   ressembler la génération de messages à un seul appel d'une fonction dans
   un code source C.  Le seul paramètre directement accepté par
   <code class="function">ereport</code> est le niveau de sévérité.  Le message texte
   primaire et les autres éléments de messages optionnels sont
   produits par appel de fonctions auxiliaires, comme
   <code class="function">errmsg</code>, dans l'appel à
   <code class="function">ereport</code>.
  </p><p>
   Un appel typique à <code class="function">ereport</code> peut ressembler à :
   </p><pre class="programlisting">ereport(ERROR,
        errcode(ERRCODE_DIVISION_BY_ZERO),
        errmsg("division by zero"));
   </pre><p>
   Le niveau de sévérité de l'erreur est ainsi positionné à <code class="literal">ERROR</code>
   (une erreur banale).  L'appel à <code class="function">errcode</code> précise
   l'erreur SQLSTATE en utilisant une macro définie dans
   <code class="filename">src/include/utils/errcodes.h</code>.  L'appel à
   <code class="function">errmsg</code> fournit le message texte primaire.
  </p><p>
   Vous verrez aussi fréquemment cet ancien style, avec un ensemble
   supplémentaire de parenthèses entourant les appels de fonction
   auxiliaire :
   </p><pre class="programlisting">
ereport(ERROR,
        (errcode(ERRCODE_DIVISION_BY_ZERO),
         errmsg("division by zero")));
   </pre><p>
   Les parenthèses supplémentaires sont nécessaires pour les versions de
   <span class="productname">PostgreSQL</span> antérieures à la version 12, et sont
   depuis optionnelles.
  </p><p>
   Exemple plus complexe :
   </p><pre class="programlisting">ereport(ERROR,
        errcode(ERRCODE_AMBIGUOUS_FUNCTION),
        errmsg("function %s is not unique",
               func_signature_string(funcname, nargs,
                                     NIL, actual_arg_types)),
        errhint("Unable to choose a best candidate function. "
                "You might need to add explicit typecasts."));
   </pre><p>
   Cela illustre l'utilisation des codes de formatage pour intégrer des
   valeurs d'exécution dans un message texte.  Un message
   <span class="quote">« <span class="quote">conseil</span> »</span>, optionnel, est également fourni. Les appels de
   fonction auxiliaire peuvent être écrits dans n'importe quel ordre, bien que la
   convention soit de faire apparaître <code class="function">errcode</code> et
   <code class="function">errmsg</code> en premier.
  </p><p>
   Si le niveau de sévérité est <code class="literal">ERROR</code> ou plus,
   <code class="function">ereport</code> annule l'exécution de la requête en cours
   et ne rend pas la main à l'appelant.  Si le niveau de
   sévérité est moins qu'<code class="literal">ERROR</code>, <code class="function">ereport</code>
   rend la main normalement.
  </p><p>
   Les routines auxiliaires disponibles pour <code class="function">ereport</code>
   sont :
   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      <code class="function">errcode(sqlerrcode)</code> précise le code SQLSTATE de
      l'identifiant erreur pour la condition.  Si cette routine
      n'est pas appelée, l'identifiant l'erreur est, par défaut,
      <code class="literal">ERRCODE_INTERNAL_ERROR</code> quand le niveau de sévérité de
      l'erreur est <code class="literal">ERROR</code> ou plus haut,
      <code class="literal">ERRCODE_WARNING</code> quand le niveau d'erreur est
      <code class="literal">WARNING</code> et <code class="literal">ERRCODE_SUCCESSFUL_COMPLETION</code>
      pour <code class="literal">NOTICE</code> et inférieur.  Bien que ces valeurs par
      défaut soient souvent commodes, il faut se demander si elles
      sont appropriées avant d'omettre l'appel à
      <code class="function">errcode()</code>.
     </p></li><li class="listitem"><p>
      <code class="function">errmsg(const char *msg, ...)</code> indique le message
      texte primaire de l'erreur et les possibles valeurs d'exécutions
      à y insérer.  Les insertions sont précisées par les codes
      de formatage dans le style <code class="function">sprintf</code>. En plus des
      codes de formatage standard acceptés par <code class="function">sprintf</code>,
      le code <code class="literal">%m</code> peut être utilisé pour insérer le message
      d'erreur retourné par <code class="function">strerror</code> pour la valeur
      courante de <code class="literal">errno</code>.
      <a href="#ftn.id-1.10.7.3.10.2.2.1.7" class="footnote"><sup class="footnote" id="id-1.10.7.3.10.2.2.1.7">[16]</sup></a>
      <code class="literal">%m</code> ne nécessite aucune entrée correspondante dans la
      liste de paramètres pour <code class="function">errmsg</code>.  Notez que la
      chaîne de caractères du message sera passée à travers
      <code class="function">gettext</code> pour une possible adaptation linguistique
      avant que les codes de formatage ne soient exécutés.
     </p></li><li class="listitem"><p>
      <code class="function">errmsg_internal(const char *msg, ...)</code> fait la même
      chose que <code class="function">errmsg</code> à l'exception que la chaîne de
      caractères du message ne sera ni traduite ni incluse dans le dictionnaire
      de messages d'internationalisation.  Cela devrait être utilisé
      pour les cas qui <span class="quote">« <span class="quote">ne peuvent pas arriver</span> »</span> et pour
      lesquels il n'est probablement pas intéressant de déployer un
      effort de traduction.
     </p></li><li class="listitem"><p>
      <code class="function">errmsg_plural(const char *fmt_singular, const char *fmt_plural,
       unsigned long n, ...)</code> est identique à <code class="function">errmsg</code>
      mais avec le support pour plusieurs formes de pluriel du message.
      <em class="replaceable"><code>fmt_singular</code></em> est le format singulier de
      l'anglais, <em class="replaceable"><code>fmt_plural</code></em> est le format pluriel en
      anglais, <em class="replaceable"><code>n</code></em> est la valeur entière qui détermine
      la forme utilisée. Les arguments restants sont formatés suivant la chaîne
      de format sélectionnée. Pour plus d'informations, voir
      <a class="xref" href="nls-programmer.html#NLS-GUIDELINES" title="55.2.2. Guide d'écriture des messages">Section 55.2.2</a>.
     </p></li><li class="listitem"><p>
      <code class="function">errdetail(const char *msg, ...)</code> fournit un message
      <span class="quote">« <span class="quote">détail</span> »</span> optionnel ; cela est utilisé quand il y a des
      informations supplémentaires qu'il semble inadéquat de mettre
      dans le message primaire. La chaîne de caractères du message est
      traitée de la même manière que celle de <code class="function">errmsg</code>.
     </p></li><li class="listitem"><p>
      <code class="function">errdetail_internal(const char *msg, ...)</code> est
      identique à <code class="function">errdetail</code>, sauf que le message ne
      sera ni traduit ni inclut dans le dictionnaire des messages à
      traduire. Elle doit être utilisée pour les messages de niveau détail
      pour lequel un effort de traduction est inutile, par exemple parce
      qu'ils sont trop techniques pour que cela soit utile à la majorité
      des utilisateurs.
     </p></li><li class="listitem"><p>
      <code class="function">errdetail_plural(const char *fmt_singular, const char *fmt_plural,
       unsigned long n, ...)</code> est identique à <code class="function">errdetail</code>
      mais avec le support de plusieurs formes de pluriel pour le message. Pour
      plus d'information, voir <a class="xref" href="nls-programmer.html#NLS-GUIDELINES" title="55.2.2. Guide d'écriture des messages">Section 55.2.2</a>.
     </p></li><li class="listitem"><p>
      <code class="function">errdetail_log(const char *msg, ...)</code> est identique à
      <code class="function">errdetail</code> sauf que cette chaîne ne va que dans les
      traces du serveur. Elle n'est jamais envoyée au client. Si
      <code class="function">errdetail</code> (ou un de ses équivalents ci-dessus)
      et <code class="function">errdetail_log</code> sont
      utilisées ensemble, alors une chaîne est envoyés au client et l'autre dans
      les traces du serveur. C'est utile pour les détails d'erreur qui concernent
      la sécurité ou qui sont trop techniques pour être inclus dans le rapport
      envoyé au client.
     </p></li><li class="listitem"><p>
      <code class="function">errdetail_log_plural(const char *fmt_singular, const char
       *fmt_plural, unsigned long n, ...)</code> est identique à
      <code class="function">errdetail_log</code>, mais avec le support de plusieurs
      formes de pluriel pour le message.
      Pour plus d'informations, voir <a class="xref" href="nls-programmer.html#NLS-GUIDELINES" title="55.2.2. Guide d'écriture des messages">Section 55.2.2</a>.
     </p></li><li class="listitem"><p>
      <code class="function">errhint(const char *msg, ...)</code> fournit un message
      <span class="quote">« <span class="quote">conseil</span> »</span> optionnel ; cela est utilisé pour offrir des
      suggestions sur la façon de régler un problème, par opposition aux
      détails effectifs au sujet de ce qui a mal tourné.  La chaîne de
      caractères du message est traitée de la même manière que celle de
      <code class="function">errmsg</code>.
     </p></li><li class="listitem"><p>
      <code class="function">errhint_plural(const char *fmt_singular, const
      char *fmt_plural, unsigned long n, ...)</code> est identique à
      <code class="function">errhint</code>, mais avec le support de plusieurs formes
      plurielles du message. Pour plus d'informations, voir <a class="xref" href="nls-programmer.html#NLS-GUIDELINES" title="55.2.2. Guide d'écriture des messages">Section 55.2.2</a>.
     </p></li><li class="listitem"><p>
      <code class="function">errcontext(const char *msg, ...)</code> n'est normalement
      pas appelée directement depuis un site de message de
      <code class="function">ereport</code> mais plutôt elle est utilisée dans les
      fonctions de rappels <code class="literal">error_context_stack</code> pour fournir
      des informations à propos du contexte dans lequel une erreur
      s'est produite, comme les endroits courants dans la fonction PL.
      La chaîne de caractères du message est traitée de la même manière
      que celle de <code class="function">errmsg</code>. À l'inverse des autres
      fonctions auxiliaires, celle-ci peut être appelée plus d'une fois
      dans un appel de <code class="function">ereport</code> ; les chaînes successives
      ainsi fournies sont concaténées et séparées pas des caractères
      d'interlignes (NL).
     </p></li><li class="listitem"><p>
      <code class="function">errposition(int cursorpos)</code> spécifie l'endroit
      textuel d'une erreur dans la chaîne de caractères de la
      requête. Actuellement, c'est seulement utile pour les erreurs
      détectées dans les phases d'analyses lexicales et syntaxiques du
      traitement de la requête.
     </p></li><li class="listitem"><p>
      <code class="function">errtable(Relation rel)</code> spécifie une relation dont le
      nom et le schéma doivent être inclus comme champs auxiliaires du rapport
      d'erreur.
     </p></li><li class="listitem"><p>
      <code class="function">errtablecol(Relation rel, int attnum)</code> indique une
      colonne dont le nom, le nom de la table et le nom du schéma doivent être
      inclus comme champs auxiliaires du rapport d'erreur.
     </p></li><li class="listitem"><p>
      <code class="function">errtableconstraint(Relation rel, const char *conname)</code>
      spécifie une contrainte de table dont le nom, le nom de la table et le
      nom du schéma doivent être inclus comme champs du rapport d'erreur. Les
      index doivent être considérés comme des contraintes dans ce but, qu'ils
      soient ou non associés à une entrée dans
      <code class="structname">pg_constraint</code>. Faites attention à fournir la
      relation principale sous-jacente et non pas l'index lui-même, via
      <code class="literal">rel</code>.
     </p></li><li class="listitem"><p>
      <code class="function">errdatatype(Oid datatypeOid)</code> spécifie un type de
      données dont le nom et le nom du schéma doivent être inclus comme
      champs auxiliaires dans le rapport d'erreur.
     </p></li><li class="listitem"><p>
      <code class="function">errdomainconstraint(Oid datatypeOid, const char *conname)</code>
      spécifie une contrainte de domaine dont le nom, le nom du domaine et le
      nom du schéma doivent être inclus comme champs auxiliaires du rapport
      d'erreur.
     </p></li><li class="listitem"><p>
      <code class="function">errcode_for_file_access()</code> est une fonction commode
      qui sélectionne l'identifiant d'erreur SQLSTATE approprié pour
      une défaillance dans l'appel système relatif à l'accès d'un
      fichier.  Elle utilise le <code class="literal">errno</code> sauvegardé pour
      déterminer quel code d'erreur générer.  Habituellement cela
      devrait être utilisé en combinaison avec <code class="literal">%m</code> dans le
      texte du message d'erreur primaire.
     </p></li><li class="listitem"><p>
      <code class="function">errcode_for_socket_access()</code> est une fonction commode
      qui sélectionne l'identifiant d'erreur SQLSTATE approprié pour
      une défaillance dans l'appel système relatif à un socket.
     </p></li><li class="listitem"><p>
      <code class="function">errhidestmt(bool hide_stmt)</code> peut être appelé pour
      indiquer la suppression de la portion <code class="literal">STATEMENT:</code> d'un
      message dans le journal applicatif de postmaster. Habituellement, c'est
      approprié si le texte du message contient déjà l'instruction en cours.
     </p></li><li class="listitem"><p>
      <code class="function">errhidecontext(bool hide_ctx)</code> peut être appelé pour
      spécifier la suppression de la portion <code class="literal">CONTEXT:</code> d'un
      message dans les traces de postmaster. Ceci devrait seulement être utilisé
      pour les messages verbeux de débogage où l'inclusion répétée de contexte
      ferait grossir les journaux trop fortement.
     </p></li></ul></div><p>
  </p><div class="note"><h3 class="title">Note</h3><p>
    Au moins une des fonctions <code class="function">errtable</code>,
    <code class="function">errtablecol</code>, <code class="function">errtableconstraint</code>,
    <code class="function">errdatatype</code> ou <code class="function">errdomainconstraint</code>
    doivent être utilisées dans un appel à <code class="function">ereport</code>. Ces
    fonctions existent pour permettre aux applications d'extraire le nom de
    l'objet de la base associé à l'erreur sans avoir à examiner le texte du
    messahe d'erreur potentiellement traduit. Ces fonctions doivent être
    utilisées dans les rapports d'erreur pour lesquels il est probable que
    les applications voudraient une gestion automatique des erreurs. À partir
    de <span class="productname">PostgreSQL</span> 9.3, une couverture complète existe
    pour les erreurs de la classe SQLSTATE 23 (violation des contraintes
    d'intégrité), mais il est probable que cette couverture soit étendue dans
    les prochaines versions.
   </p></div><p>
   Il y a une plus ancienne fonction nommée <code class="function">elog</code>, qui
   est toujours largement utilisée.  Un appel à <code class="function">elog</code> :
   </p><pre class="programlisting">elog(niveau, "chaine format", ...);</pre><p>
    est strictement équivalent à :
</p><pre class="programlisting">ereport(level, errmsg_internal("chaine format", ...));</pre><p>
    Le code d'erreur SQLSTATE est toujours celui par défaut,
    la chaîne de caractères du message n'est pas sujette à traduction.
    Par conséquent,
    <code class="function">elog</code> ne devrait être utilisé que pour les erreurs
    internes et l'enregistrement de trace de débogage de bas niveau.
    N'importe quel message susceptible d'intéresser
    les utilisateurs ordinaires devrait passer par
    <code class="function">ereport</code>.  Néanmoins, il y a suffisamment de contrôles
    des erreurs internes qui <span class="quote">« <span class="quote">ne peuvent pas arriver</span> »</span> dans le
    système, pour que <code class="function">elog</code> soit toujours largement
    utilisée ; elle est préférée pour ces messages du fait de sa simplicité
    d'écriture.
   </p><p>
    Des conseils sur l'écriture de bons messages d'erreur peuvent
    être trouvés dans la <a class="xref" href="error-style-guide.html" title="54.3. Guide de style des messages d'erreur">Section 54.3</a>.
   </p><div class="footnotes"><br /><hr style="width:100; text-align:left;margin-left: 0" /><div id="ftn.id-1.10.7.3.10.2.2.1.7" class="footnote"><p><a href="#id-1.10.7.3.10.2.2.1.7" class="para"><sup class="para">[16] </sup></a>
        C'est-à-dire la valeur qui était courante quand l'appel à
        <code class="function">ereport</code> a été atteinte ; les changements
        d'<code class="literal">errno</code> dans les routines auxiliaires de rapports
        ne l'affecteront pas.  Cela ne sera pas vrai si vous devez
        écrire explicitement <code class="literal">strerror(errno)</code> dans la liste
        de paramètres de <code class="function">errmsg</code> ; en conséquence ne faites
        pas comme ça.
       </p></div></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="source-format.html" title="54.1. Formatage"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 54.1. Formatage</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="source.html" title="Chapitre 54. Conventions de codage pour PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/error-message-reporting.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="error-style-guide.html" title="54.3. Guide de style des messages d&#x27;erreur">54.3. Guide de style des messages d&#x27;erreur <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/error-message-reporting.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/sources.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
