<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>19.5. Arrêter le serveur</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="kernel-resources.html" title="19.4. Gérer les ressources du noyau" /><link rel="next" href="upgrading.html" title="19.6. Mise à jour d'une instance PostgreSQL" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="runtime.html">Configuration du serveur et mise en place</a></span> » <span class="breadcrumb-node">Arrêter le serveur</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="kernel-resources.html" title="19.4. Gérer les ressources du noyau">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="runtime.html" title="Chapitre 19. Configuration du serveur et mise en place">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="upgrading.html" title="19.6. Mise à jour d'une instance PostgreSQL">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">19.4. Gérer les ressources du noyau </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 19.6. Mise à jour d'une instance <span class="productname">PostgreSQL</span></td></tr></table></div><div class="sect1" id="SERVER-SHUTDOWN"><div class="titlepage"><div><div><h2 class="title" style="clear: both">19.5. Arrêter le serveur <a href="#SERVER-SHUTDOWN" class="id_link">#</a></h2></div></div></div><a id="id-1.6.6.8.2" class="indexterm"></a><p>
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
  </p></div></div></body></html>