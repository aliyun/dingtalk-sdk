<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vexclusive_1_0\Models\GetIosCertificateExpiryResponseBody;

use AlibabaCloud\SDK\Dingtalk\Vexclusive_1_0\Models\GetIosCertificateExpiryResponseBody\result\certificates;
use AlibabaCloud\Tea\Model;

class result extends Model
{
    /**
     * @var certificates[]
     */
    public $certificates;

    /**
     * @var int
     */
    public $refreshedAtMillis;
    protected $_name = [
        'certificates' => 'certificates',
        'refreshedAtMillis' => 'refreshedAtMillis',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->certificates) {
            $res['certificates'] = [];
            if (null !== $this->certificates && \is_array($this->certificates)) {
                $n = 0;
                foreach ($this->certificates as $item) {
                    $res['certificates'][$n++] = null !== $item ? $item->toMap() : $item;
                }
            }
        }
        if (null !== $this->refreshedAtMillis) {
            $res['refreshedAtMillis'] = $this->refreshedAtMillis;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return result
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['certificates'])) {
            if (!empty($map['certificates'])) {
                $model->certificates = [];
                $n = 0;
                foreach ($map['certificates'] as $item) {
                    $model->certificates[$n++] = null !== $item ? certificates::fromMap($item) : $item;
                }
            }
        }
        if (isset($map['refreshedAtMillis'])) {
            $model->refreshedAtMillis = $map['refreshedAtMillis'];
        }

        return $model;
    }
}
