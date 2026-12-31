<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models;

use AlibabaCloud\Tea\Model;

class QueryCollectionClaimTradesRequest extends Model
{
    /**
     * @description This parameter is required.
     *
     * @example 202601011200000000001
     *
     * @var string
     */
    public $businessId;
    protected $_name = [
        'businessId' => 'businessId',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->businessId) {
            $res['businessId'] = $this->businessId;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return QueryCollectionClaimTradesRequest
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['businessId'])) {
            $model->businessId = $map['businessId'];
        }

        return $model;
    }
}
