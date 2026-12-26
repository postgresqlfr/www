<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>47.5. Visibilité des modifications de données</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="spi-spi-start-transaction.html" title="SPI_start_transaction" /><link rel="next" href="spi-exemples.html" title="47.6. Exemples" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-node">Visibilité des modifications de données</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-start-transaction.html" title="SPI_start_transaction">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi.html" title="Chapitre 47. Interface de programmation serveur">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-exemples.html" title="47.6. Exemples">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_start_transaction </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 47.6. Exemples</td></tr></table></div><div class="sect1" id="SPI-VISIBILITY"><div class="titlepage"><div><div><h2 class="title" style="clear: both">47.5. Visibilité des modifications de données <a href="#SPI-VISIBILITY" class="id_link">#</a></h2></div></div></div><p>
    Les règles suivantes gouvernent la visibilité des modifications de données dans
    les fonctions qui utilisent SPI (ou tout autre fonction C) :

    </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
       Pendant l'exécution de la commande SQL, toute modification de données faite par
       la commande est invisible à la commande. Par exemple, dans la commande :
       </p><pre class="programlisting">INSERT INTO a SELECT * FROM a;
       </pre><p>
       les lignes insérées sont invisibles à la partie <code class="command">SELECT</code>.
      </p></li><li class="listitem"><p>
       Les modifications effectuées par une commande C sont visibles par toutes
       les commandes qui sont lancées après C, peu importe qu'elles soient
       lancées à l'intérieur de C (pendant l'exécution de C) ou après que C soit
       terminée.
      </p></li><li class="listitem"><p>
       Les commandes exécutées via SPI à l'intérieur d'une fonction appelée
       par une commande SQL (soit une fonction ordinaire, soit un trigger)
       suivent une des règles ci-dessus suivant le commutateur
       lecture/écriture passé à SPI. Les commandes exécutées en mode lecture
       seule suivent la première règle : elles ne peuvent pas voir
       les modifications de la commande appelante. Les commandes exécutées
       en mode lecture/écriture suivent la deuxième règle : elles
       peuvent voir toutes les modifications réalisées jusqu'à maintenant.
      </p></li><li class="listitem"><p>
       Tous les langages standards de procédures initialisent le mode
       lecture/écriture suivant l'attribut de volatilité de la fonction.
       Les commandes des fonctions <code class="literal">STABLE</code> et
       <code class="literal">IMMUTABLE</code> sont réalisées en mode lecture seule alors que
       les fonctions <code class="literal">VOLATILE</code> sont réalisées en mode
       lecture/écriture. Alors que les auteurs de fonctions C sont capables
       de violer cette convention, il est peu probable que cela soit une
       bonne idée de le faire.
      </p></li></ul></div><p>
   </p><p>
    La section suivante contient un exemple qui illustre
    l'application de ces règles.
   </p></div></div></body></html>