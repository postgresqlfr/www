<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>21.11. Authentification RADIUS</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="auth-ldap.html" title="21.10. Authentification LDAP" /><link rel="next" href="auth-cert.html" title="21.12. Authentification de certificat" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="client-authentication.html">Authentification du client</a></span> » <span class="breadcrumb-node">Authentification RADIUS</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="auth-ldap.html" title="21.10. Authentification LDAP">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="client-authentication.html" title="Chapitre 21. Authentification du client">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="auth-cert.html" title="21.12. Authentification de certificat">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">21.10. Authentification LDAP </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 21.12. Authentification de certificat</td></tr></table></div><div class="sect1" id="AUTH-RADIUS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">21.11. Authentification RADIUS <a href="#AUTH-RADIUS" class="id_link">#</a></h2></div></div></div><a id="id-1.6.8.18.2" class="indexterm"></a><p>
   Cette méthode d'authentification opère de façon similaire à
   <code class="literal">password</code> sauf qu'il existe la méthode RADIUS pour la
   vérification du mot de passe. RADIUS est seulement utilisé pour valider
   des pairs nom utilisateur / mot de passe. Du coup, l'utilisateur doit déjà
   exister dans la base de données avant que RADIUS puisse être utilisé pour
   l'authentification.
  </p><p>
   Lors de l'utilisation de l'authentification RADIUS, un message de demande
   d'accès (<span class="foreignphrase"><em class="foreignphrase">Access Request</em></span>) sera envoyé au
   serveur RADIUS configuré. Cette demande sera du type
   <span class="quote">« <span class="quote">authentification seule</span> »</span> (<code class="literal">Authenticate
    Only</code>) et incluera les paramètres pour le nom de l'utilisateur,
   son mot de passe (chiffré) et un identifiant NAS (<code class="literal">NAS
    Identifier</code>). La demande sera chiffrée en utilisant un secret
   partagé avec le serveur. Le serveur RADIUS répond à cette demande avoir
   soit <code class="literal">Access Accept</code> soit <code class="literal">Access
    Reject</code>. Il n'y a pas de support des comptes RADIUS.
  </p><p>
   Plusieurs serveurs RADIUS peuvent être spécifiés, auquel cas ils seront
   testés de manière séquentielle. Si une réponse négative est reçue d'un
   serveur, l'authentification échouera. Si aucune réponse n'est reçue, le
   serveur qui suit dans la liste sera essayé. Pour spécifier plusieurs
   serveurs, séparez les noms de serveurs par des virgules et placez la liste
   entre guillemets double. Si plusieurs serveurs sont spécifiés, toutes les
   autres options RADIUS peuvent également être indiquées en tant que liste
   séparée par des virgules, pour s'appliquer individuellement à chaque
   serveur. Elles peuvent également être spécifiées indépendemment. Dans ce
   cas, elles seront appliquées à tous les serveurs.
  </p><p>
   Les options de configuration suivantes sont supportées par RADIUS :
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">radiusservers</code></span></dt><dd><p>
       Les noms DNS et/ou adresses IP des serveurs RADIUS pour
       l'authentification. Ce paramètre est requis.
      </p></dd><dt><span class="term"><code class="literal">radiussecrets</code></span></dt><dd><p>
       Les secrets partagés utilisés lors de discussions sécurisées avec les
       serveurs RADIUS. Il doit y avoir exactement la même valeur sur le
       serveur PostgreSQL et sur le serveur RADIUS. Il est recommandé
       d'utiliser une chaîne d'au moins 16 caractères. Ce paramètre est
       requis.
       </p><div class="note"><h3 class="title">Note</h3><p>
         Le vecteur de chiffrement utilisé sera un chiffrement fort seulement
         si <span class="productname">PostgreSQL</span> a été compilé avec le
         support d'<span class="productname">OpenSSL</span>. Dans les autres cas,
         la transmission au serveur RADIUS peut seulement être considérée
         comme caché, et non pas sécurisé, et des mesures de sécurité
         externes doivent être appliquées si nécessaire.
        </p></div><p>
      </p></dd><dt><span class="term"><code class="literal">radiusports</code></span></dt><dd><p>
       Les numéros de port sur les serveurs RADIUS pour la connexion. Si aucun
       port n'est indiqué, le port RADIUS par défaut (<code class="literal">1812</code>)
       sera utilisé.
      </p></dd><dt><span class="term"><code class="literal">radiusidentifiers</code></span></dt><dd><p>
       Les chaînes à utiliser comme identifiants NAS (<code class="literal">NAS
        Identifier</code>) dans les demandes RADIUS. Ce paramètre peut être
       utilisé, par exemple, pour identifier l'instance auquel l'utilisateur
       tente de se connecter. C'est utilisable pour des vérifications sur les
       serveurs RADIUS. Si aucune identifiant n'est spécifié, la valeur par
       défaut, <code class="literal">postgresql</code>, sera utilisée.
      </p></dd></dl></div><p>
  </p><p>
   S'il est nécessaire d'avoir une virgule ou un espace blanc dans la valeur
   d'un paramètre RADIUS, ceci peut se faire en entourant la valeur de
   guillemets doubles, mais ceci peut devenir compliqué car deux niveaux de
   guillemets doubles sont maintenant nécessaires. Voici un exemple d'espace
   bland dans les chaînes de secret RADIUS :
   </p><pre class="programlisting">
host ... radius radiusservers="server1,server2" radiussecrets="""secret one"",""secret two"""
   </pre><p>
  </p></div></div></body></html>