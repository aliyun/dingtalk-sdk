<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetServiceQualityInspectionResponseBody\result\groupList;

use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetServiceQualityInspectionResponseBody\result\groupList\itemList\citations;
use AlibabaCloud\Tea\Model;

class itemList extends Model
{
    /**
     * @var citations[]
     */
    public $citations;

    /**
     * @var float
     */
    public $decimalScore;

    /**
     * @var string
     */
    public $flowName;

    /**
     * @var string
     */
    public $highlights;

    /**
     * @var string
     */
    public $isHit;

    /**
     * @var string
     */
    public $name;

    /**
     * @var string
     */
    public $reason;

    /**
     * @var int
     */
    public $score;

    /**
     * @var string
     */
    public $script;
    protected $_name = [
        'citations' => 'citations',
        'decimalScore' => 'decimalScore',
        'flowName' => 'flowName',
        'highlights' => 'highlights',
        'isHit' => 'isHit',
        'name' => 'name',
        'reason' => 'reason',
        'score' => 'score',
        'script' => 'script',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->citations) {
            $res['citations'] = [];
            if (null !== $this->citations && \is_array($this->citations)) {
                $n = 0;
                foreach ($this->citations as $item) {
                    $res['citations'][$n++] = null !== $item ? $item->toMap() : $item;
                }
            }
        }
        if (null !== $this->decimalScore) {
            $res['decimalScore'] = $this->decimalScore;
        }
        if (null !== $this->flowName) {
            $res['flowName'] = $this->flowName;
        }
        if (null !== $this->highlights) {
            $res['highlights'] = $this->highlights;
        }
        if (null !== $this->isHit) {
            $res['isHit'] = $this->isHit;
        }
        if (null !== $this->name) {
            $res['name'] = $this->name;
        }
        if (null !== $this->reason) {
            $res['reason'] = $this->reason;
        }
        if (null !== $this->score) {
            $res['score'] = $this->score;
        }
        if (null !== $this->script) {
            $res['script'] = $this->script;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return itemList
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['citations'])) {
            if (!empty($map['citations'])) {
                $model->citations = [];
                $n = 0;
                foreach ($map['citations'] as $item) {
                    $model->citations[$n++] = null !== $item ? citations::fromMap($item) : $item;
                }
            }
        }
        if (isset($map['decimalScore'])) {
            $model->decimalScore = $map['decimalScore'];
        }
        if (isset($map['flowName'])) {
            $model->flowName = $map['flowName'];
        }
        if (isset($map['highlights'])) {
            $model->highlights = $map['highlights'];
        }
        if (isset($map['isHit'])) {
            $model->isHit = $map['isHit'];
        }
        if (isset($map['name'])) {
            $model->name = $map['name'];
        }
        if (isset($map['reason'])) {
            $model->reason = $map['reason'];
        }
        if (isset($map['score'])) {
            $model->score = $map['score'];
        }
        if (isset($map['script'])) {
            $model->script = $map['script'];
        }

        return $model;
    }
}
