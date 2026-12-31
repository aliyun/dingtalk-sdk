<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\BindKanjianRecordTaskResponseBody;

use AlibabaCloud\Tea\Model;

class result extends Model
{
    /**
     * @var string
     */
    public $executionId;

    /**
     * @var bool
     */
    public $success;

    /**
     * @var string
     */
    public $versionNo;
    protected $_name = [
        'executionId' => 'executionId',
        'success' => 'success',
        'versionNo' => 'versionNo',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->executionId) {
            $res['executionId'] = $this->executionId;
        }
        if (null !== $this->success) {
            $res['success'] = $this->success;
        }
        if (null !== $this->versionNo) {
            $res['versionNo'] = $this->versionNo;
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
        if (isset($map['executionId'])) {
            $model->executionId = $map['executionId'];
        }
        if (isset($map['success'])) {
            $model->success = $map['success'];
        }
        if (isset($map['versionNo'])) {
            $model->versionNo = $map['versionNo'];
        }

        return $model;
    }
}
