<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vconference_1_0\Models;

use AlibabaCloud\Tea\Model;

class GetResourceOverviewRequest extends Model
{
    /**
     * @description This parameter is required.
     *
     * @var string
     */
    public $business;
    protected $_name = [
        'business' => 'business',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->business) {
            $res['business'] = $this->business;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return GetResourceOverviewRequest
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['business'])) {
            $model->business = $map['business'];
        }

        return $model;
    }
}
