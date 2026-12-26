<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>55.6. Types de données des messages</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="protocol-logical-replication.html" title="55.5. Logical Streaming Replication Protocol" /><link rel="next" href="protocol-message-formats.html" title="55.7. Formats de message" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="protocol.html">Protocole Frontend/Backend</a></span> » <span class="breadcrumb-node">Types de données des messages</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="protocol-logical-replication.html" title="55.5. Logical Streaming Replication Protocol">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="protocol.html" title="Chapitre 55. Protocole Frontend/Backend">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="protocol-message-formats.html" title="55.7. Formats de message">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">55.5. Logical Streaming Replication Protocol </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 55.7. Formats de message</td></tr></table></div><div class="sect1" id="PROTOCOL-MESSAGE-TYPES"><div class="titlepage"><div><div><h2 class="title" style="clear: both">55.6. Types de données des messages <a href="#PROTOCOL-MESSAGE-TYPES" class="id_link">#</a></h2></div></div></div><p>
   Cette section décrit les types de données de base utilisés dans les
   messages.
  </p><div class="variablelist"><dl class="variablelist"><dt><span class="term">Int<em class="replaceable"><code>n</code></em>(<em class="replaceable"><code>i</code></em>)</span></dt><dd><p>
      Un entier sur <em class="replaceable"><code>n</code></em> bits dans l'ordre d'octet
      réseau (l'octet le plus significatif en premier).
      Si <em class="replaceable"><code>i</code></em> est précisé, il s'agit de la valeur
      exacte qui apparaîtra, sinon la valeur est variable.
      Par exemple, Int16, Int32(42).
     </p></dd><dt><span class="term">Int<em class="replaceable"><code>n</code></em>[<em class="replaceable"><code>k</code></em>]</span></dt><dd><p>
      Un tableau d'entiers de <em class="replaceable"><code>k</code></em>
      <em class="replaceable"><code>n</code></em> bits, chacun dans l'ordre d'octet réseau.
      La longueur du tableau <em class="replaceable"><code>k</code></em> est toujours
      déterminée par un champ précédent dans le message.
      Par exemple, Int16[M].
     </p></dd><dt><span class="term">String(<em class="replaceable"><code>s</code></em>)</span></dt><dd><p>
      Une chaîne terminée par un octet nul (chaîne du type C). Il n'y a pas
      de limitation spécifique de longueur sur les chaînes.
      Si <em class="replaceable"><code>s</code></em> est indiqué, il s'agit de la valeur
      exacte qui apparaîtra. Sinon la valeur est variable.
      Par exemple, String, String("user").
     </p><div class="note"><h3 class="title">Note</h3><p>
       <span class="emphasis"><em>Il n'y a pas de limite prédéfinie</em></span> sur la longueur
       d'une chaîne qui peut être renvoyée par le backend. Une bonne
       stratégie de codage pour un client est d'utiliser un tampon expansif
       pour que tout ce qui puisse être stocké en mémoire soit accepté. Si
       ce n'est pas faisable, lire la chaîne et ignorer les caractères en fin
       qui ne rentrent pas dans le tampon de taille fixe.
      </p></div></dd><dt><span class="term">Byte<em class="replaceable"><code>n</code></em>(<em class="replaceable"><code>c</code></em>)</span></dt><dd><p>
      Exactement <em class="replaceable"><code>n</code></em> octets. Si la largeur du champ
      <em class="replaceable"><code>n</code></em> n'est pas une constante, il est toujours
      déterminable à partir d'un champ précédent dans le message. Si
      <em class="replaceable"><code>c</code></em> est indiqué, il s'agit de la valeur exacte.
      Par exemple, Byte2, Byte1('\n').
     </p></dd></dl></div></div></div></body></html>