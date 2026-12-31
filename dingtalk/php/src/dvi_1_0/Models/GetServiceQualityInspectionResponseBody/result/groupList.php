<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetServiceQualityInspectionResponseBody\result;

use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetServiceQualityInspectionResponseBody\result\groupList\itemList;
use AlibabaCloud\Tea\Model;

class groupList extends Model
{
    /**
     * @var float
     */
    public $decimalScore;

    /**
     * @var itemList[]
     */
    public $itemList;

    /**
     * @var string
     */
    public $name;

    /**
     * @var int
     */
    public $score;
    protected $_name = [
        'decimalScore' => 'decimalScore',
        'itemList' => 'itemList',
        'name' => 'name',
        'score' => 'score',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->decimalScore) {
            $res['decimalScore'] = $this->decimalScore;
        }
        if (null !== $this->itemList) {
            $res['itemList'] = [];
            if (null !== $this->itemList && \is_array($this->itemList)) {
                $n = 0;
                foreach ($this->itemList as $item) {
                    $res['itemList'][$n++] = null !== $item ? $item->toMap() : $item;
                }
            }
        }
        if (null !== $this->name) {
            $res['name'] = $this->name;
        }
        if (null !== $this->score) {
            $res['score'] = $this->score;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return groupList
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['decimalScore'])) {
            $model->decimalScore = $map['decimalScore'];
        }
        if (isset($map['itemList'])) {
            if (!empty($map['itemList'])) {
                $model->itemList = [];
                $n = 0;
                foreach ($map['itemList'] as $item) {
                    $model->itemList[$n++] = null !== $item ? itemList::fromMap($item) : $item;
                }
            }
        }
        if (isset($map['name'])) {
            $model->name = $map['name'];
        }
        if (isset($map['score'])) {
            $model->score = $map['score'];
        }

        return $model;
    }
}
