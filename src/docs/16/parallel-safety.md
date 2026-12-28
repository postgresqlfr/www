---
title: "15.4. Sécurité de la parallélisation"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="parallel-query.html">Requêtes parallélisées</a></span> » <span class="breadcrumb-node">Sécurité de la parallélisation</span><div class="supported-versions">Supported Versions: <a href="../18/parallel-safety.html">18</a> / <a href="../17/parallel-safety.html">17</a> / <strong>16</strong> / <a href="../15/parallel-safety.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="parallel-plans.html" title="15.3. Plans parallélisés"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 15.3. Plans parallélisés</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="parallel-query.html" title="Chapitre 15. Requêtes parallélisées"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/parallel-safety.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="admin.html" title="Partie III. Administration du serveur">Partie III. Administration du serveur <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 15\.4\. Sécurité de la parallélisation { id="PARALLEL-SAFETY" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="parallel-safety.html#PARALLEL-LABELING">15.4.1. Marquage de parallélisation pour les fonctions et agrégats</a></span></dt></dl></div><p>
   Le planificateur classifie les opérations impliquées dans une requête
   comme étant à <em class="firstterm">parallélisation sûre</em>,
   <em class="firstterm">parallélisation restreinte</em>, ou
   <em class="firstterm">parallélisation non sûre</em>. Une opération
   à parallélisation sûre
   est une opération n'entrant pas en conflit avec une
   requête parallélisée. Une opération à parallélisation restreinte
   ne peut pas être exécutée par un
   <span class="foreignphrase"><em class="foreignphrase">worker</em></span> parallélisé, mais peut l'être
   par le <span class="foreignphrase"><em class="foreignphrase">leader</em></span> pendant
   l'exécution. De ce fait, les opérations à parallélisation
   restreinte ne peuvent jamais survenir sous un nœud
   <code class="literal">Gather</code> ou <code class="literal">Gather Merge</code>. Une
   opération à parallélisation non sûre ne peut être exécutée dans une
   requête parallélisée, y compris au niveau du
   <span class="foreignphrase"><em class="foreignphrase">leader</em></span>. Quand une requête contient quoi que
   ce soit de non sûr à paralléliser, la parallélisation y est
   complètement désactivée.
  </p><p>
   Les opérations suivantes sont toujours à parallélisation restreinte.
  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     Parcours de CTE (<span class="foreignphrase"><em class="foreignphrase">Common Table Expressions</em></span>).
    </p></li><li class="listitem"><p>
     Parcours de tables temporaires.
    </p></li><li class="listitem"><p>
     Parcours de tables externes, sauf si le wrapper de données distantes a
     une API <code class="literal">IsForeignScanParallelSafe</code> qui indique le
     contraire.
    </p></li><li class="listitem"><p>
     Nœuds du plan pour lesquels un <code class="literal">InitPlan</code> est
     attaché.
    </p></li><li class="listitem"><p>
     Nœuds du plan qui référencent un <code class="literal">SubPlan</code> corrélé.
    </p></li></ul></div></div>

### 15\.4\.1\. Marquage de parallélisation pour les fonctions et agrégats { id="PARALLEL-LABELING" }

<div class="pgContent"><p>
    Le planificateur ne peut pas déterminer automatiquement si une fonction ou
    un agrégat définis par un utilisateur est à parallélisation sûre,
    restreinte ou non sûre, car cela nécessiterait de pouvoir prédire
    chaque opération réalisable par la fonction. En général, c'est équivalent au
    problème de l'arrêt et de ce fait, impossible.
    Même pour des fonctions simples où cela pourrait se faire, nous n'essayons
    pas, car ce serait coûteux et sujet à erreurs. À la place, toutes les
    fonctions définies par des utilisateurs sont supposées à parallélisation non sûre
    sauf indication contraire. Lors de l'utilisation des
    instructions <a class="xref" href="sql-createfunction.html" title="CREATE FUNCTION"><span class="refentrytitle">CREATE FUNCTION</span></a> et <a class="xref" href="sql-alterfunction.html" title="ALTER FUNCTION"><span class="refentrytitle">ALTER FUNCTION</span></a>, un marquage est possible en spécifiant
    <code class="literal">PARALLEL SAFE</code>, <code class="literal">PARALLEL RESTRICTED</code>
    ou <code class="literal">PARALLEL UNSAFE</code> suivant ce qui est approprié. Lors
    de l'utilisation de <a class="xref" href="sql-createaggregate.html" title="CREATE AGGREGATE"><span class="refentrytitle">CREATE AGGREGATE</span></a>, l'option
    <code class="literal">PARALLEL</code> peut être spécifiée comme
    <code class="literal">SAFE</code>, <code class="literal">RESTRICTED</code> ou
    <code class="literal">UNSAFE</code>.
   </p><p>
    Les fonctions et agrégats doivent être marqués <code class="literal">PARALLEL
     UNSAFE</code> s'ils écrivent dans la base, accèdent à des séquences,
    modifient l'état de la transaction même temporairement (par exemple, une
    fonction PL/pgSQL qui définit un bloc <code class="literal">EXCEPTION</code> pour
    récupérer des erreurs), ou font des modifications persistantes sur les
    paramètres. De façon similaire, les fonctions doivent être marquées
    <code class="literal">PARALLEL RESTRICTED</code> si elles accèdent à des tables
    temporaires, à l'état de connexion du client, à des curseurs, à des
    requêtes préparées ou à un quelconque état local du processus serveur que le système
    ne peut pas synchroniser entre les différents
    <span class="foreignphrase"><em class="foreignphrase">workers</em></span>. Par exemple,
    <code class="literal">setseed</code> et <code class="literal">random</code> sont à
    parallélisation restreinte pour cette dernière raison.
   </p><p>
    En général, si une fonction est marquée comme étant sûre alors qu'elle ne
    l'est pas, ou si elle est marquée restreinte alors que sa
    parallélisation en fait n'est pas sûre, elle
    peut être cause d'erreurs ou de réponses fausses lors de
    l'utilisation dans une requête parallélisée. Les fonctions en langage C
    peuvent en théorie avoir des comportements indéfinis en cas de mauvais
    marquage, car le système n'a aucun moyen de se défendre contre du code C
    arbitraire. Cela étant dit, dans la plupart des cas, le résultat ne sera pas
    pire qu'avec toute autre fonction. En cas de doute, le mieux est probablement
    de marquer les fonctions en tant que <code class="literal">UNSAFE</code>.
   </p><p>
    Si une fonction exécutée avec un <span class="foreignphrase"><em class="foreignphrase">worker</em></span>
    parallèle acquiert des verrous non détenus par le
    <span class="foreignphrase"><em class="foreignphrase">leader</em></span>, par exemple en exécutant une
    requête sur une table non référencée dans la requête, ces verrous seront
    relâchés à la sortie du <span class="foreignphrase"><em class="foreignphrase">worker</em></span>, et non pas
    à la fin de la transaction. Si vous écrivez une fonction qui fait cela et
    que cette différence de comportement a une importance pour vous, marquez ces
    fonctions comme <code class="literal">PARALLEL RESTRICTED</code> pour vous assurer
    qu'elles ne s'exécutent qu'au sein du
    <span class="foreignphrase"><em class="foreignphrase">leader</em></span>.
   </p><p>
    Notez que le planificateur de requêtes ne cherche pas à différer
    l'évaluation des fonctions ou agrégats à parallélisation restreinte
    impliqués dans la requête pour obtenir un meilleur plan. Donc, par
    exemple, si une clause <code class="literal">WHERE</code> appliquée à une table
    particulière est à parallélisation restreinte, le planificateur ne
    tentera pas de placer le parcours de cette table dans une portion
    parallélisée du plan. Dans certains cas, il serait possible
    (voire efficace) d'inclure le parcours de cette table dans la
    partie parallélisée de la requête et de différer l'évaluation de la
    clause <code class="literal">WHERE</code> afin qu'elle se déroule au-dessus du
    nœud <code class="literal">Gather</code>. Néanmoins, le planificateur ne le
    fait pas.
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="parallel-plans.html" title="15.3. Plans parallélisés"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 15.3. Plans parallélisés</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="parallel-query.html" title="Chapitre 15. Requêtes parallélisées"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/parallel-safety.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="admin.html" title="Partie III. Administration du serveur">Partie III. Administration du serveur <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/parallel-safety.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/parallel.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
