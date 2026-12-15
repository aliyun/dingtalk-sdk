<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\ListKanjianTasksResponseBody\result\items;

use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\ListKanjianTasksResponseBody\result\items\reportFields\options;
use AlibabaCloud\Tea\Model;

class reportFields extends Model
{
    /**
     * @example f2
     *
     * @var string
     */
    public $id;

    /**
     * @example 迎宾情况
     *
     * @var string
     */
    public $label;

    /**
     * @var bool
     */
    public $listVisible;

    /**
     * @var options[]
     */
    public $options;

    /**
     * @example 是否对每位进店顾客打招呼
     *
     * @var string
     */
    public $requirement;

    /**
     * @example single_select
     *
     * @var string
     */
    public $type;
    protected $_name = [
        'id' => 'id',
        'label' => 'label',
        'listVisible' => 'listVisible',
        'options' => 'options',
        'requirement' => 'requirement',
        'type' => 'type',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->id) {
            $res['id'] = $this->id;
        }
        if (null !== $this->label) {
            $res['label'] = $this->label;
        }
        if (null !== $this->listVisible) {
            $res['listVisible'] = $this->listVisible;
        }
        if (null !== $this->options) {
            $res['options'] = [];
            if (null !== $this->options && \is_array($this->options)) {
                $n = 0;
                foreach ($this->options as $item) {
                    $res['options'][$n++] = null !== $item ? $item->toMap() : $item;
                }
            }
        }
        if (null !== $this->requirement) {
            $res['requirement'] = $this->requirement;
        }
        if (null !== $this->type) {
            $res['type'] = $this->type;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return reportFields
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['id'])) {
            $model->id = $map['id'];
        }
        if (isset($map['label'])) {
            $model->label = $map['label'];
        }
        if (isset($map['listVisible'])) {
            $model->listVisible = $map['listVisible'];
        }
        if (isset($map['options'])) {
            if (!empty($map['options'])) {
                $model->options = [];
                $n = 0;
                foreach ($map['options'] as $item) {
                    $model->options[$n++] = null !== $item ? options::fromMap($item) : $item;
                }
            }
        }
        if (isset($map['requirement'])) {
            $model->requirement = $map['requirement'];
        }
        if (isset($map['type'])) {
            $model->type = $map['type'];
        }

        return $model;
    }
}
