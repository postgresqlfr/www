---
title: "39.6. Règles et statut de commande"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="rules.html">Système de règles</a></span> » <span class="breadcrumb-node">Règles et statut de commande</span><div class="supported-versions">Supported Versions: <a href="../18/rules-status.html">18</a> / <strong>17</strong> / <a href="../16/rules-status.html">16</a> / <a href="../15/rules-status.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="rules-privileges.html" title="39.5. Règles et droits">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="rules.html" title="Chapitre 39. Système de règles">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="rules-triggers.html" title="39.7. Règles contre triggers">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">39.5. Règles et droits </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 39.7. Règles contre triggers</td></tr></table></div></div>

## 39\.6\. Règles et statut de commande { id="RULES-STATUS" }

<div class="pgContent"><p>
   Le serveur <span class="productname">PostgreSQL</span> renvoie une chaîne de
   statut de commande, comme <code class="literal">insert 149592 1</code>, pour chaque commande
   qu'il reçoit. C'est assez simple lorsqu'il n'y a pas de règles impliquées.
   Mais qu'arrive-t'il lorsque la requête est réécrite par des règles ?
  </p><p>
   Les règles affectent le statut de la commande de cette façon :

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      S'il n'y a pas de règle <code class="literal">instead</code> inconditionnelle pour la
      requête, alors la requête donnée originellement sera exécutée et son
      statut de commande sera renvoyé comme d'habitude. (Mais notez que s'il y
      avait des règles <code class="literal">instead</code> conditionnelles, la négation de leur
      qualifications sera ajouté à la requête initiale. Ceci pourrait réduire
      le nombre de lignes qu'il traite et, si c'est le cas, le statut rapporté
      en sera affecté.)
     </p></li><li class="listitem"><p>
      S'il y a des règles <code class="literal">instead</code> inconditionnelles pour la
      requête, alors la requête originale ne sera pas exécutée du tout. Dans ce
      cas, le serveur renverra le statut de la commande pour la dernière
      requête qui a été insérée par une règle <code class="literal">instead</code>
      (conditionnelle ou non) et est du même type de commande
      (<code class="command">insert</code>, <code class="command">update</code> ou
      <code class="command">delete</code>) que la requête originale. Si aucune requête ne
      rencontrant ces pré-requis n'est ajoutée à une règle, alors le statut de
      commande renvoyé affiche le type de requête original et annule le
      compteur de ligne et le champ OID.
     </p></li></ul></div><p>
  </p><p>
   Le programmeur peut s'assurer que toute règle <code class="literal">instead</code> désirée
   est celle qui initialise le statut de commande dans le deuxième cas en
   lui donnant un nom de règle étant le dernier en ordre alphabétique parmi les
   règles actives pour qu'elle soit appliquée en dernier.
  </p></div>
