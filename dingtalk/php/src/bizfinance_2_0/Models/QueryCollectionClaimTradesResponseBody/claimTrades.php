<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryCollectionClaimTradesResponseBody;

use AlibabaCloud\Tea\Model;

class claimTrades extends Model
{
    /**
     * @var string
     */
    public $claimAmount;

    /**
     * @var string
     */
    public $detailId;

    /**
     * @var string
     */
    public $receiptId;

    /**
     * @var string
     */
    public $verificationId;
    protected $_name = [
        'claimAmount' => 'claimAmount',
        'detailId' => 'detailId',
        'receiptId' => 'receiptId',
        'verificationId' => 'verificationId',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->claimAmount) {
            $res['claimAmount'] = $this->claimAmount;
        }
        if (null !== $this->detailId) {
            $res['detailId'] = $this->detailId;
        }
        if (null !== $this->receiptId) {
            $res['receiptId'] = $this->receiptId;
        }
        if (null !== $this->verificationId) {
            $res['verificationId'] = $this->verificationId;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return claimTrades
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['claimAmount'])) {
            $model->claimAmount = $map['claimAmount'];
        }
        if (isset($map['detailId'])) {
            $model->detailId = $map['detailId'];
        }
        if (isset($map['receiptId'])) {
            $model->receiptId = $map['receiptId'];
        }
        if (isset($map['verificationId'])) {
            $model->verificationId = $map['verificationId'];
        }

        return $model;
    }
}
