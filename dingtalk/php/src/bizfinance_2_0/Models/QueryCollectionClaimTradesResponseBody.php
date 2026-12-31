<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models;

use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryCollectionClaimTradesResponseBody\claimTrades;
use AlibabaCloud\Tea\Model;

class QueryCollectionClaimTradesResponseBody extends Model
{
    /**
     * @var claimTrades[]
     */
    public $claimTrades;
    protected $_name = [
        'claimTrades' => 'claimTrades',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->claimTrades) {
            $res['claimTrades'] = [];
            if (null !== $this->claimTrades && \is_array($this->claimTrades)) {
                $n = 0;
                foreach ($this->claimTrades as $item) {
                    $res['claimTrades'][$n++] = null !== $item ? $item->toMap() : $item;
                }
            }
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return QueryCollectionClaimTradesResponseBody
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['claimTrades'])) {
            if (!empty($map['claimTrades'])) {
                $model->claimTrades = [];
                $n = 0;
                foreach ($map['claimTrades'] as $item) {
                    $model->claimTrades[$n++] = null !== $item ? claimTrades::fromMap($item) : $item;
                }
            }
        }

        return $model;
    }
}
