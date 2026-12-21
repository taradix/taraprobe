TaraProbe
=========

.. image:: https://github.com/taradix/taraprobe/actions/workflows/test.yml/badge.svg
   :target: https://github.com/taradix/taraprobe/actions/workflows/test.yml
   :alt: Test

The metrics agent on each taradix host. It federates the Prometheus of the
projects on its host, with the host's own metrics, for tarapulse to federate.

Each host has a compose file, ``compose.<host>.yml``, which joins the networks
of the projects on that host and sets its scrape configs, in
``prometheus/<host>/``. Every series carries a ``host`` label.

Setup
-----

In ``/srv/taraprobe``:

.. code-block:: sh

   cp .env.example .env    # set COMPOSE_FILE

A push to main deploys to morbo, nibbler and bender, one at a time. Each host
has a GitHub environment of the same name with the ``SSH_HOST``, ``SSH_USER``,
``SSH_PRIVATE_KEY`` and ``SSH_PORT`` secrets, and a deploy key for
``/usr/local/bin/deploy /srv/taraprobe``.


Contributing
------------

See `how to contribute <https://github.com/taradix/.github/blob/main/docs/CONTRIBUTING.md>`_.
