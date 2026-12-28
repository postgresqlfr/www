---
title: "19.5. Arrêter le serveur"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="runtime.html">Configuration du serveur et mise en place</a></span> » <span class="breadcrumb-node">Arrêter le serveur</span><div class="supported-versions">Supported Versions: <a href="../18/server-shutdown.html">18</a> / <a href="../17/server-shutdown.html">17</a> / <strong>16</strong> / <a href="../15/server-shutdown.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="kernel-resources.html" title="19.4. Gérer les ressources du noyau"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 19.4. Gérer les ressources du noyau</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="runtime.html" title="Chapitre 19. Configuration du serveur et mise en place"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/server-shutdown.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="upgrading.html" title="19.6. Mise à jour d&#x27;une instance PostgreSQL">19.6. Mise à jour d&#x27;une instance PostgreSQL <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 19\.5\. Arrêter le serveur { id="SERVER-SHUTDOWN" }

<div class="pgContent"><a id="id-1.6.6.8.2" class="indexterm"></a><p>
Il existe plusieurs façons d'arrêter le serveur de bases de données. Au
final, elles se basent toutes sur l'envoi d'un signal au processus serveur
principal.
</p><p>
Si vous utilisez une version pré-packagée de
<span class="productname">PostgreSQL</span> et que vous avez utilisé les outils du
paquet pour démarrer le serveur, alors vous devriez aussi utiliser les
outils du paquet pour arrêter le serveur. Consultez la documentation du
paquet pour les détails.
</p><p>
Lors d'une gestion directe du serveur, vous pouvez contrôler le type d'arrêt
en envoyant différents signaux au processus
<code class="command">postgres</code> :

</p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><span class="systemitem">SIGTERM</span><a id="id-1.6.6.8.5.2.1.1.2" class="indexterm"></a></span></dt><dd><p>
   C'est le mode d'<em class="firstterm">arrêt intelligent</em>.
   Après réception de <span class="systemitem">SIGTERM</span>, le serveur
   désactive les nouvelles connexions mais permet aux sessions en cours de
   terminer leur travail normalement. Il s'arrête seulement après que toutes
   les sessions se sont terminées normalement. C'est l'arrêt intelligent
   (<em class="firstterm">smart shutdown</em>).
   Si le serveur est en restauration quand une demande d'arrêt
   intelligent est envoyée, la restauration et la réplication en flux
   seront stoppées seulement une fois que toutes les autres sessions ont
   terminé.
  </p></dd><dt><span class="term"><span class="systemitem">sigint</span><a id="id-1.6.6.8.5.2.2.1.2" class="indexterm"></a></span></dt><dd><p>
   C'est le mode d'<em class="firstterm">arrêt rapide</em>.
   Le serveur désactive les nouvelles connexions et envoie à tous
   les processus serveur le signal <span class="systemitem">sigterm</span>, qui les
   fera annuler leurs transactions courantes pour quitter rapidement. Il
   attend ensuite la fin de tous les processus serveur et s'arrête finalement.
  </p></dd><dt><span class="term"><span class="systemitem">sigquit</span><a id="id-1.6.6.8.5.2.3.1.2" class="indexterm"></a></span></dt><dd><p>
   C'est le mode d'<em class="firstterm">arrêt immédiat</em>. Le serveur enverra
   <span class="systemitem">SIGQUIT</span> à tous les processus fils et attendra
   qu'ils se terminent. Ceux qui ne se terminent pas au bout de cinq secondes
   se verront envoyés un signal <span class="systemitem">SIGKILL</span> par le
   processus père <code class="command">postgres</code>, qui les arrêtera sans attendre
   plus. Ceci peut amener à un redémarrage en mode restauration (de ce fait,
   ceci n'est recommandé que dans les cas d'urgence).
  </p></dd></dl></div><p>
</p><p>
Le programme <a class="xref" href="app-pg-ctl.html" title="pg_ctl"><span class="refentrytitle"><span class="application">pg_ctl</span></span></a> fournit une interface agréable
pour envoyer ces signaux dans le but d'arrêter le serveur. Autrement, vous
pouvez envoyer le signal directement en utilisant <code class="command">kill</code>
sur les systèmes autres que Windows. Le <acronym class="acronym">PID</acronym> du processus
<code class="command">postgres</code> peut être trouvé en utilisant le programme
<code class="command">ps</code> ou à partir du fichier
<code class="filename">postmaster.pid</code> dans le répertoire des données.
Par exemple, pour exécuter un arrêt rapide :
</p><pre class="screen">$ <strong class="userinput"><code>kill -int `head -1 /usr/local/pgsql/data/postmaster.pid`</code></strong></pre><p>
  </p><div class="important"><h3 class="title">Important</h3><p>
    Il vaut mieux de ne pas utiliser <span class="systemitem">SIGKILL</span> pour arrêter
    le serveur. Le faire empêchera le serveur de libérer la mémoire partagée et
    les sémaphores. De plus, <span class="systemitem">SIGKILL</span> tue
    le processus <code class="command">postgres</code> sans lui laisser le temps de
    relayer ce signal à ses sous-processus, donc il peut aussi être nécessaire
    de tuer chaque sous-processus à la main.
   </p></div><p>
   Pour terminer une session donnée tout en permettant aux autres de
   continuer, utilisez <code class="function">pg_terminate_backend()</code>
   (voir <a class="xref" href="functions-admin.html#FUNCTIONS-ADMIN-SIGNAL-TABLE" title="Tableau 9.90. Fonctions d'envoi de signaux">Tableau 9.90</a>) ou envoyez un signal
   <span class="systemitem">SIGTERM</span> au processus fils associé à cette session.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="kernel-resources.html" title="19.4. Gérer les ressources du noyau"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 19.4. Gérer les ressources du noyau</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="runtime.html" title="Chapitre 19. Configuration du serveur et mise en place"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/server-shutdown.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="upgrading.html" title="19.6. Mise à jour d&#x27;une instance PostgreSQL">19.6. Mise à jour d&#x27;une instance PostgreSQL <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/server-shutdown.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/runtime.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
